"""Run six pinned MiniWoB++ browser checks and two negative controls locally."""

import argparse
import json
import re
import subprocess
import time
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from importlib.metadata import version
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright


UPSTREAM_COMMIT = "63ef788082fc5f51bd8f134ff8135831f6621457"
CASES = (
    ("click-button", 13, "positive"),
    ("click-button-sequence", 42, "positive"),
    ("click-link", 17, "positive"),
    ("enter-text", 29, "positive"),
    ("click-checkboxes", 53, "positive"),
    ("click-color", 11, "positive"),
    ("click-button-sequence", 42, "negative"),
    ("enter-text", 29, "negative"),
)
ACTION_LIMIT = 8
ACTION_TIMEOUT_MS = 2_000


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


@contextmanager
def serve(directory):
    handler = partial(QuietHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            worker.join()


class Actions:
    def __init__(self):
        self.trace = []

    def _record(self, label):
        if len(self.trace) >= ACTION_LIMIT:
            raise RuntimeError("Action budget exhausted")
        self.trace.append(label)

    def click(self, target, label):
        self._record(f"click {label}")
        target.click(timeout=ACTION_TIMEOUT_MS)

    def fill(self, target, text):
        self._record(f"fill {text!r}")
        target.fill(text, timeout=ACTION_TIMEOUT_MS)


def act(page, task, instruction, variant, actions):
    area = page.locator("#area")

    if task == "click-button-sequence":
        labels = ("ONE", "TWO") if variant == "positive" else ("TWO", "ONE")
        for label in labels:
            actions.click(area.get_by_role("button", name=label, exact=True), label)
        return

    if task == "click-checkboxes":
        labels = re.fullmatch(r"Select (.+) and click Submit\.", instruction)[1]
        if labels != "nothing":
            for label in labels.split(", "):
                actions.click(area.get_by_text(label, exact=True), label)
        actions.click(area.get_by_role("button", name="Submit", exact=True), "Submit")
        return

    if task == "click-color":
        # Map the visible prompt to a CSS color, then match the rendered swatches.
        sample = page.locator("#query-color")
        if sample.count():
            color = sample.evaluate("(el) => getComputedStyle(el).backgroundColor")
        else:
            name = page.locator("#query .bold").inner_text()
            color = page.evaluate(
                """name => {
                    const swatch = document.createElement('span');
                    swatch.style.color = name;
                    document.body.append(swatch);
                    const normalized = getComputedStyle(swatch).color;
                    swatch.remove();
                    return normalized;
                }""",
                name,
            )
        swatches = area.locator(".color")
        colors = swatches.evaluate_all(
            "(nodes) => nodes.map((el) => getComputedStyle(el).backgroundColor)"
        )
        actions.click(swatches.nth(colors.index(color)), color)
        return

    quoted = re.search(r'"([^"]+)"', instruction)[1]
    if task == "click-button":
        actions.click(area.get_by_role("button", name=quoted, exact=True).first, quoted)
    elif task == "click-link":
        actions.click(area.locator(".alink").get_by_text(quoted, exact=True).first, quoted)
    elif task == "enter-text":
        text = quoted if variant == "positive" else quoted + "!"
        actions.fill(area.get_by_role("textbox"), text)
        actions.click(area.get_by_role("button", name="Submit", exact=True), "Submit")


def run_case(browser, base_url, task, seed, variant):
    context = browser.new_context(viewport={"width": 800, "height": 600})
    try:
        context.route(
            "**/*",
            lambda route: route.continue_()
            if route.request.url.startswith(base_url + "/")
            else route.abort(),
        )
        page = context.new_page()
        page.goto(f"{base_url}/miniwob/{task}.html", wait_until="load")
        page.locator("#sync-task-cover").wait_for(state="visible", timeout=5_000)
        page.evaluate(
            """seed => {
                Math.seedrandom(seed);
                core.startEpisodeReal();
            }""",
            seed,
        )
        instruction = page.locator("#query").inner_text()
        actions = Actions()
        start = time.perf_counter()
        act(page, task, instruction, variant, actions)
        page.wait_for_function("WOB_DONE_GLOBAL === true", timeout=2_000)
        elapsed = round((time.perf_counter() - start) * 1000)
        score = page.evaluate(
            """() => ({
                raw_reward: WOB_RAW_REWARD_GLOBAL,
                timed_reward: WOB_REWARD_GLOBAL,
                reason: WOB_REWARD_REASON
            })"""
        )
        return {
            "task": task,
            "seed": seed,
            "variant": variant,
            "instruction": instruction,
            "actions": actions.trace,
            "elapsed_ms": elapsed,
            **score,
        }
    finally:
        context.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite-root", type=Path, required=True, help="MiniWoB++ checkout")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--channel", choices=("chrome", "msedge"))
    args = parser.parse_args()
    suite = args.suite_root.resolve()
    revision = subprocess.check_output(
        ["git", "-C", str(suite), "rev-parse", "HEAD"], text=True
    ).strip()
    if revision != UPSTREAM_COMMIT:
        parser.error(f"checkout must be at {UPSTREAM_COMMIT}, got {revision}")
    if subprocess.check_output(
        ["git", "-C", str(suite), "status", "--porcelain", "--", "miniwob/html"],
        text=True,
    ).strip():
        parser.error("restore the pinned task files before running")
    html = suite / "miniwob" / "html"
    with serve(html) as url, sync_playwright() as playwright:
        options = {"channel": args.channel} if args.channel else {}
        browser = playwright.chromium.launch(**options)
        try:
            browser_version = browser.version
            episodes = [run_case(browser, url, *case) for case in CASES]
        finally:
            browser.close()
    report = {
        "suite": "MiniWoB++",
        "revision": revision,
        "policy": "task-specific scripted DOM/CSS control, no model",
        "playwright": version("playwright"),
        "browser_channel": args.channel or "chromium",
        "browser_version": browser_version,
        "action_limit": ACTION_LIMIT,
        "action_timeout_ms": ACTION_TIMEOUT_MS,
        "episodes": episodes,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Wrote {len(episodes)} episodes to {args.output}")
    mismatches = [
        entry["task"] + "/" + entry["variant"]
        for entry in episodes
        if entry["raw_reward"] != (1 if entry["variant"] == "positive" else -1)
    ]
    if mismatches:
        print("Unexpected grader outcomes: " + ", ".join(mismatches))
    return int(bool(mismatches))


if __name__ == "__main__":
    raise SystemExit(main())

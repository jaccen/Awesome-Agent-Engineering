"""Build the two self-contained Astra Lab pages for GitHub Pages."""
import base64
import json
import re
from pathlib import Path

from astra_showcase import DATA, validate_cases

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "astra"
OUTPUT = ROOT / "dist/astra"
GUIDES = ROOT / "data/specials/astra-guides.json"


def validate_guides(guides):
    if not isinstance(guides, list) or not guides:
        raise ValueError("Expected at least one guide")
    ids = set()
    for guide in guides:
        slug = guide["id"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug in ids:
            raise ValueError(f"Invalid or duplicate guide ID {slug}")
        ids.add(slug)
        if guide["group"] not in {"protocol", "craft", "check", "general"} or not guide["sections"]:
            raise ValueError(f"{slug}: invalid group or missing sections")
        fields = [guide["title"], guide["summary"]]
        if "example" in guide:
            fields.append(guide["example"])
        for section in guide["sections"]:
            fields.extend([section["title"], section["text"]])
        for field in fields:
            if not all(field[lang].strip() for lang in ("zh", "en")):
                raise ValueError(f"{slug}: missing translation")


def build():
    cases = json.loads((ROOT / DATA).read_text(encoding="utf-8"))
    validate_cases(cases)
    for case in cases:
        if case.get("category") not in {"3d", "game", "ui", "video", "code", "test"}:
            raise ValueError(f"{case['id']}: invalid category")
        if "duration" in case and (not isinstance(case["duration"], int) or case["duration"] <= 0):
            raise ValueError(f"{case['id']}: expected positive integer seconds")

    guides = json.loads(GUIDES.read_text(encoding="utf-8"))
    validate_guides(guides)
    bundle("index.html", "ASTRA_CASES", cases, ["style.css"], ["orbit.js", "app.js"])
    bundle("guides.html", "ASTRA_GUIDES", guides, ["style.css", "guides.css"], ["guides.js"])


def bundle(page, variable, records, styles, scripts):
    def read(name):
        return (SOURCE / name).read_text(encoding="utf-8-sig")

    html = read(page)
    logo = base64.b64encode((SOURCE / "mark.svg").read_bytes()).decode("ascii")
    html = html.replace('="mark.svg"', f'="data:image/svg+xml;base64,{logo}"')
    for name in styles:
        tag = f'<link rel="stylesheet" href="{name}">'
        if tag not in html:
            raise ValueError(f"Missing stylesheet reference for {name}")
        html = html.replace(tag, f'<style>\n{read(name)}\n</style>')
    # Escape markup in contributor text before embedding it in a script element.
    payload = json.dumps(records, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    inline = [f"window.{variable}={payload};"]
    for name in scripts:
        tag = f'<script defer src="{name}"></script>'
        if tag not in html:
            raise ValueError(f"Missing script reference for {name}")
        html = html.replace(tag, "")
        inline.append(read(name))
    html = html.replace("</body>", "\n".join(f"<script>\n{js}\n</script>" for js in inline) + "\n</body>")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / page).write_text(html, encoding="utf-8", newline="\n")
    print(f"Built {OUTPUT / page} with {len(records)} entries")


if __name__ == "__main__":
    build()

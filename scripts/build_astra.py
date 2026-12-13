"""Bundle Astra Lab into a portable HTML file for GitHub Pages."""
import base64
import json
from pathlib import Path

from astra_showcase import DATA, validate_cases

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "astra"
OUTPUT = ROOT / "dist/astra/index.html"


def build():
    cases = json.loads((ROOT / DATA).read_text(encoding="utf-8"))
    validate_cases(cases)
    for case in cases:
        if case.get("category") not in {"3d", "game", "ui", "video", "code", "test"}:
            raise ValueError(f"{case['id']}: invalid category")
        if "duration" in case and (not isinstance(case["duration"], int) or case["duration"] <= 0):
            raise ValueError(f"{case['id']}: expected positive integer seconds")

    def read(name):
        return (SOURCE / name).read_text(encoding="utf-8-sig")

    html = read("index.html")
    logo = base64.b64encode((SOURCE / "mark.svg").read_bytes()).decode("ascii")
    html = html.replace('="mark.svg"', f'="data:image/svg+xml;base64,{logo}"')
    html = html.replace('<link rel="stylesheet" href="style.css">', f'<style>\n{read("style.css")}\n</style>')
    # Escape markup in contributor text before embedding it in a script element.
    payload = json.dumps(cases, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    scripts = [f"window.ASTRA_CASES={payload};"]
    for name in ("orbit.js", "app.js"):
        tag = f'<script defer src="{name}"></script>'
        if tag not in html:
            raise ValueError(f"Missing script reference for {name}")
        html = html.replace(tag, "")
        scripts.append(read(name))
    html = html.replace("</body>", "\n".join(f"<script>\n{js}\n</script>" for js in scripts) + "\n</body>")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html, encoding="utf-8", newline="\n")
    print(f"Built {OUTPUT} with {len(cases)} cases")


if __name__ == "__main__":
    build()

"""Build both Astra galleries from the same reviewed cases."""

import json
import re
from datetime import date
from html import escape

DATA = "data/specials/gpt-6.3-astra.json"
MARKER = "<!-- astra:gallery -->"
PAGES = {"zh": "docs/gpt-6.3-astra-cn.md", "en": "docs/gpt-6.3-astra.md"}


def validate_cases(cases):
    if not isinstance(cases, list) or not cases:
        raise ValueError("expected a nonempty case list")
    ids = {"gallery"}
    sources = set()
    for case in cases:
        slug = case["id"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug in ids:
            raise ValueError(f"invalid or repeated anchor {slug!r}")
        ids.add(slug)
        if case["source"] in sources:
            raise ValueError(f"{slug}: duplicate source")
        sources.add(case["source"])
        date.fromisoformat(case["published"])
        urls = [case["source"], case["cover"]]
        if "video" in case:
            urls.append(case["video"])
        urls.extend(link["url"] for link in case["links"])
        if any(not re.fullmatch(r'https://[^\s"<>]+', url) for url in urls):
            raise ValueError(f"{slug}: expected HTTPS links")
        for lang in PAGES:
            fields = [case[lang][key] for key in ("title", "result", "analysis", "check")]
            if any("prompt" in case[key] for key in PAGES):
                fields.append(case[lang]["prompt"])
            fields.extend(link[lang] for link in case["links"])
            if not all(isinstance(s, str) and s.strip() for s in [case["author"], *fields]):
                raise ValueError(f"{slug}: incomplete {lang} entry")


def gallery_table(cases, lang):
    lines = ["<table>"]
    for start in range(0, len(cases), 3):
        lines.append("<tr>")
        for case in cases[start:start + 3]:
            title = escape(case[lang]["title"])
            target = escape(case.get("video", case["source"]))
            icon = "▶" if "video" in case else "↗"
            lines.extend([
                '<td width="33%" valign="top">',
                f'<a href="{target}"><img src="{escape(case["cover"])}" '
                f'width="260" alt="{title}"></a><br>',
                f'<strong><a href="#{case["id"]}">{title}</a></strong> '
                f'<a href="{target}">{icon}</a><br>',
                f'<sub>{escape(case[lang]["result"])}</sub>',
                "</td>",
            ])
        lines.append("</tr>")
    lines.extend(["</table>", ""])
    return lines


def render(cases, lang):
    zh = lang == "zh"
    gallery = "案例画廊" if zh else "Gallery"
    video = "视频" if zh else "Video"
    prompt = "试做提示词（本站编写）" if zh else "Practice prompt by the editors"
    lines = [f"<!-- Generated from {DATA} by scripts/sync_carriers.py -->", ""]
    regular = [case for case in cases if not case.get("featured")]
    featured = [case for case in cases if case.get("featured")]
    for case in featured + regular:
        if regular and case is regular[0]:
            lines.extend(['<a name="gallery"></a>', "", f"## {gallery} ({len(regular)})", ""])
            lines.extend(gallery_table(regular, lang))
        copy = case[lang]
        links = [f'[{case["author"]}]({case["source"]}) · {case["published"]}']
        if "video" in case:
            links.append(f'[{video}]({case["video"]})')
        links.extend(f'[{link[lang]}]({link["url"]})' for link in case["links"])
        lines.extend([f'<a name="{case["id"]}"></a>', "", f'## {copy["title"]}', ""])
        if case.get("featured"):
            lines.extend([f'[![{copy["title"]}]({case["cover"]})]({case["source"]})', ""])
        lines.extend([
            " · ".join(links), "", copy["result"], "", copy["analysis"], "",
            f'**动手验证**　{copy["check"]}' if zh else f'**Try it** — {copy["check"]}',
            "",
        ])
        if "prompt" in copy:
            lines.extend([f'**{prompt}**', "", f'> {copy["prompt"]}', ""])
        if not case.get("featured"):
            lines.extend([f"[↑ {gallery}](#gallery)", ""])
    return "\n".join(lines)


def sync_showcase(root, *, check):
    try:
        cases = json.loads((root / DATA).read_text(encoding="utf-8"))
        validate_cases(cases)
    except (KeyError, TypeError, ValueError, OSError) as exc:
        return [f"{DATA}: {exc}"]
    errors = []
    for lang, relative in PAGES.items():
        path = root / relative
        content = path.read_text(encoding="utf-8") if path.exists() else ""
        if content.count(MARKER) != 1:
            errors.append(f"{relative}: expected one {MARKER}")
            continue
        updated = content.split(MARKER)[0] + MARKER + "\n" + render(cases, lang)
        if updated != content:
            if check:
                errors.append(f"{relative}: stale gallery; run python scripts/sync_carriers.py")
            else:
                path.write_text(updated, encoding="utf-8", newline="\n")
                print(f"Updated {relative}")
    return errors

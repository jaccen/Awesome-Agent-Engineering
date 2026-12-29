#!/usr/bin/env python3
"""Validate knowledge-base data and its current public Markdown catalogs."""

import json
import re
from collections import Counter
from datetime import date
from urllib.parse import urlsplit

from sync_carriers import GROUPS, LIBRARIES, ROOT, counts_by, sync_markdown

REQUIRED = {
    "methods": ("name", "category", "desc", "year"),
    "papers": ("title", "categories", "verification", "sources"),
    "frameworks": ("name", "repo_url", "desc"),
    "industries": ("project", "domain", "organization", "desc"),
    "startups": ("name", "category", "desc", "url"),
    "benchmarks": ("name", "domain", "desc"),
}
ARXIV_ID = re.compile(r"(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?", re.I)


def public_url(value):
    if not isinstance(value, str):
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme in {"http", "https"} and bool(parts.hostname)
    except ValueError:
        return False


def check_sources(name, row, errors, label):
    field = "repo_url" if name == "frameworks" else "url"
    if name in {"benchmarks", "frameworks", "startups", "industries"}:
        if not (name == "industries" and row.get("status") == "unverified"):
            if not public_url(row.get(field)):
                errors.append(f"{label}: missing primary {field}")
    if name == "startups" and row.get("funding"):
        funding = row.get("funding_round")
        if not isinstance(funding, dict):
            errors.append(f"{label}: funding requires a dated announcement")
            return
        try:
            date.fromisoformat(funding.get("announced_at", ""))
        except (TypeError, ValueError):
            errors.append(f"{label}: invalid funding announcement date")
        url = funding.get("source_url")
        if not public_url(url) or url not in (row.get("sources") or []):
            errors.append(f"{label}: funding source must be listed in sources")


def read_library(name, errors):
    path = ROOT / "data" / f"{name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path.name}: {exc}")
        return None
    if not isinstance(data, dict) or not isinstance(data.get(name), list):
        errors.append(f"{path.name}: expected a '{name}' list")
        return None
    if not all(isinstance(row, dict) for row in data[name]):
        errors.append(f"{path.name}: entries must be objects")
        return None
    return data


def validate_library(name, data, errors):
    rows = data[name]
    file = f"{name}.json"
    if type(data.get("count")) is not int or data["count"] != len(rows):
        errors.append(f"{file}: count is {data.get('count')!r}; expected {len(rows)}")

    seen = set()
    seen_arxiv = set()
    repositories = set()
    for index, row in enumerate(rows):
        check_sources(name, row, errors, f"{file}[{index}]")
        if name == "frameworks" and public_url(row.get("repo_url")):
            repo = urlsplit(row["repo_url"])
            if repo.hostname in {"github.com", "www.github.com"}:
                path = repo.path.rstrip("/").casefold().removesuffix(".git")
                if path in repositories:
                    errors.append(f"{file}[{index}]: duplicate GitHub project {path}")
                repositories.add(path)
        for field in REQUIRED[name]:
            value = row.get(field)
            if value is None or not value or (isinstance(value, str) and not value.strip()):
                errors.append(f"{file}[{index}]: missing or empty {field}")
        key = row.get(REQUIRED[name][0])
        if isinstance(key, str) and key.strip():
            identity = key.strip().casefold()
            if identity in seen:
                errors.append(f"{file}: duplicate '{key}'")
            seen.add(identity)
        else:
            errors.append(f"{file}[{index}]: expected a nonempty string identity")
        arxiv = row.get("arxiv_id")
        if arxiv:
            if not isinstance(arxiv, str):
                errors.append(f"{file}[{index}]: expected a string arXiv ID")
                continue
            identifier = arxiv.strip().split("/abs/", 1)[-1]
            if not ARXIV_ID.fullmatch(identifier):
                errors.append(f"{file}[{index}]: unrecognized arXiv ID '{arxiv}'")
            if name == "papers":
                identifier = re.sub(r"v\d+$", "", identifier)
                if identifier in seen_arxiv:
                    errors.append(f"{file}: duplicate arXiv ID '{identifier}'")
                seen_arxiv.add(identifier)
        if name == "methods":
            evidence = row.get("evidence")
            if isinstance(evidence, dict) and evidence.get("metadata") == "source-review-needed":
                if arxiv or evidence.get("source_url") or row.get("venue") != "Unverified":
                    errors.append(f"{file}[{index}]: unresolved method must omit its unverified citation")
        if name == "papers":
            for field in ("sources", "categories"):
                values = row.get(field)
                if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
                    errors.append(f"{file}[{index}]: expected a list of strings for {field}")

    if name in GROUPS:
        field, mapping, total = GROUPS[name]
        if all(isinstance(row.get(field), str) and row[field].strip() for row in rows):
            actual = counts_by(rows, field)
            if data.get(mapping) != dict(actual):
                errors.append(f"{file}: {mapping} does not match entry classifications")
            if type(data.get(total)) is not int or data[total] != len(actual):
                errors.append(f"{file}: {total} is {data.get(total)!r}; expected {len(actual)}")
        else:
            errors.append(f"{file}: all entries need a string {field}")
    print(f"  {file}: {len(rows)} entries, {len(seen)} unique names or titles")


def validate_catalog(name, rows, errors):
    field = GROUPS[name][0]
    identity = REQUIRED[name][0]
    path = ROOT / "docs" / f"{name}.md"
    content = path.read_text(encoding="utf-8")
    catalog = {}
    for link, group in re.findall(
        rf"^- \[[^\n\]]+\]\(#([^\n)]+)\) \(<!-- kb:{name}/([^\n]+?) -->\d+<!-- /kb -->\)$",
        content, re.M
    ):
        if group in catalog:
            errors.append(f"{path.name}: duplicate catalog group {group}")
        catalog[group] = link
    expected_groups = counts_by(rows, field).keys()
    if catalog.keys() != expected_groups:
        errors.append(f"{path.name}: catalog groups differ from {name}.json")
    for group, link in catalog.items():
        anchor = f'<a name="{link}"></a>'
        if content.count(anchor) != 1:
            errors.append(f"{path.name}: expected one anchor for {group}")
            continue
        section = content.split(anchor, 1)[1].split('<a name="', 1)[0]
        heading = re.search(r"^## (.+)$", section, re.M)
        if not heading or not heading[1].endswith(group):
            errors.append(f"{path.name}: heading and category differ at #{link}")
        cells = re.findall(r"^\| (.*?) \|", section, re.M)[1:]
        actual = Counter(re.sub(r"^\[(.+)\]\(.+\)$", r"\1", cell) for cell in cells)
        expected = Counter(row[identity] for row in rows if row[field] == group)
        if actual != expected:
            errors.append(
                f"{path.name}: {group} rows differ from {name}.json "
                f"(missing {dict(expected - actual)}, extra {dict(actual - expected)})"
            )


def main():
    print("Validating knowledge bases...")
    errors = []
    libraries = {name: read_library(name, errors) for name in LIBRARIES}
    for name, data in libraries.items():
        if data is not None:
            validate_library(name, data, errors)
    if not errors:
        errors.extend(sync_markdown(libraries, check=True))
        for name in ("industries", "startups"):
            validate_catalog(name, libraries[name][name], errors)
    if errors:
        print(f"\n[FAIL] {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"\n[PASS] {sum(len(libraries[n][n]) for n in LIBRARIES)} records and current Markdown counts agree.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

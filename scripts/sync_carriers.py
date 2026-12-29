#!/usr/bin/env python3
"""Synchronize current Markdown counts with the six knowledge bases."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from astra_showcase import sync_showcase

ROOT = Path(__file__).resolve().parents[1]
LIBRARIES = ("methods", "papers", "frameworks", "industries", "startups", "benchmarks")
GROUPS = {
    "methods": ("category", "categories", "category_count"),
    "industries": ("domain", "domains", "domain_count"),
    "startups": ("category", "categories", "category_count"),
}
CARRIERS = ("README.md", "README_CN.md", "docs/industries.md", "docs/startups.md")
COUNT = re.compile(r"(<!-- kb:([^\n]+?) -->)([\d,]+)(<!-- /kb -->)")
BADGE = re.compile(r"(https://img\.shields\.io/badge/[^\n]+?-)(\d+)(-[^\n]+\(data/([a-z]+)\.json\) <!-- kb-badge:\4 -->)")


def counts_by(rows, field):
    return Counter(row[field] for row in rows)


def metrics_for(libraries):
    metrics = {name: len(libraries[name][name]) for name in LIBRARIES}
    metrics["total"] = sum(metrics.values())
    metrics["methods-unverified"] = sum(
        (row.get("evidence") or {}).get("metadata") == "source-review-needed"
        for row in libraries["methods"]["methods"]
    )
    metrics["industries-production"] = sum(
        row.get("status") == "production" for row in libraries["industries"]["industries"]
    )
    for name, (field, label, _) in GROUPS.items():
        counts = counts_by(libraries[name][name], field)
        metrics[f"{name}-{label}"] = len(counts)
        metrics.update({f"{name}/{group}": count for group, count in counts.items()})
    years = Counter(row["published"][:4] for row in libraries["papers"]["papers"] if row.get("published"))
    metrics.update({f"papers-published-{year}": count for year, count in years.items()})
    return metrics


def sync_markdown(libraries, *, check):
    metrics = metrics_for(libraries)
    errors = []

    def replace_count(match):
        start, key, old, end = match.groups()
        value = metrics[key]
        return f"{start}{format(value, ',' if ',' in old else 'd')}{end}"

    for relative in CARRIERS:
        path = ROOT / relative
        content = path.read_text(encoding="utf-8")
        try:
            updated = COUNT.sub(replace_count, content)
            updated = BADGE.sub(lambda m: f"{m[1]}{metrics[m[4]]}{m[3]}", updated)
        except KeyError as exc:
            errors.append(f"{relative}: unknown knowledge base count {exc}")
            continue
        if updated != content:
            if check:
                errors.append(f"{relative}: stale counts; run python scripts/sync_carriers.py")
            else:
                path.write_text(updated, encoding="utf-8", newline="\n")
                print(f"Updated {relative}")
    errors.extend(sync_showcase(ROOT, check=check))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale counts without modifying files")
    args = parser.parse_args()
    libraries = {
        name: json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))
        for name in LIBRARIES
    }
    errors = sync_markdown(libraries, check=args.check)
    for error in errors:
        print(error)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())

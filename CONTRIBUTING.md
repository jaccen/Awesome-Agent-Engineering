# Contributing to Awesome-Agent-Engineering

Use this guide to add or correct agent research and engineering records. The scheduled scans produce candidate reports for review.

## How to Contribute

### 1. Add a Method / Framework / Case / Benchmark

Provide a source that supports the name and description of each entry.

- **Self-stated name**: The method/project name must appear in the paper's own title or abstract, or in the project's official repo description. No fabricated names.
- **Reachable source**: arXiv ID must resolve; GitHub URL must be live; benchmark must have a public leaderboard or paper.
- **One entry, one identity**: No duplicates. If two projects share a name, disambiguate with a suffix.
- Describe the capability or result in terms the source supports. Attribute vendor estimates and state the conditions for any metric.

#### GPT-6.3 Astra showcase

[Submit a project](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml) or [check open submissions](https://github.com/jaccen/Awesome-Agent-Engineering/issues?q=is%3Aissue%20is%3Aopen%20in%3Atitle%20Astra). Use Chinese or English. Keep the `[Astra]` prefix. The issue is public, so only include material that can be shared publicly. No code changes are needed to submit. @jaccen reviews attribution, sources, preview rights, duplicates and the model’s role before inclusion.

**For maintainers** — Follow the [review and publication steps](astra/README.md#review). Issues, comments and labels never publish a case automatically.

Add a case to [the showcase data](data/specials/gpt-6.3-astra.json) using an existing entry as a template. Keep the ID stable for inbound links. Include the creator's X post or GitHub project, a credited preview, the UTC publication date, and any public video, demo, prompt, or code. Label related tools and later versions explicitly. Write both language versions with one observable result, a source-backed explanation, and a specific check readers can try.

Use the optional `prompt` field in both languages for an original practice exercise. Link the creator's own prompt under `links`. Run `python scripts/sync_carriers.py` and `python scripts/validate_kb.py`. The two gallery pages share a source and stay separate from the six library totals.

### 2. Verification Protocol (A1–A5)

| Rule | Requirement |
|------|-------------|
| A1 | Method name self-stated in title/abstract or repo README |
| A2 | arXiv ID (if any) check the ID, title, first submission and abstract via the official API or abstract page |
| A3 | GitHub/code URL (if any) live and points to the real project |
| A4 | Venue (if any) from the paper's official metadata, not guessed |
| A5 | Description is a one-line technical summary, no hype words |

### 3. Submission Checklist

- [ ] Entry added to the correct `data/*.json` (the single source of truth)
- [ ] JSON counts and category totals match the actual rows
- [ ] Industry or startup additions are also listed under their category in `docs/industries.md` or `docs/startups.md`
- [ ] `python scripts/sync_carriers.py` refreshes the current counts in both READMEs and catalogs
- [ ] `python scripts/validate_kb.py` passes for all six libraries and both catalogs
- [ ] The description identifies what the work does. Any quantitative claim gives its source and scope.
- [ ] All sources can be shared publicly. Leave private work materials, personal identifiers, credentials, and machine-specific paths out of the contribution.
- [ ] PR description states the source URL for each new entry

### 4. Auto-Update Pipeline

Daily arXiv scans and weekly industry trend scans run automatically. If you want to **manually trigger** a scan:

```bash
python scripts/daily_arxiv_scan.py 3 --output-dir .temp/arxiv
python scripts/review_arxiv_candidates.py --limit 5 --output-dir .temp/review
python scripts/weekly_industry_scan.py --output-dir .temp/weekly
python scripts/sync_carriers.py             # refresh current Markdown counts
python scripts/validate_kb.py               # validate knowledge base integrity
```

Manual discovery uses a separate directory to protect Actions snapshots. The daily and weekly scans return 10 when they find candidates, 0 for a complete empty scan and 2 for an incomplete run. Weekly JSON keeps all returned candidates after deduplication. Markdown lists up to 50 repositories and 30 models.

The review command checks the oldest archived IDs missing from the paper and method catalogs. It reads dated Markdown and JSON in the repository reports, leaves existing reports intact and never changes a catalog. A zero exit status covers the selected metadata only. Record source dates, first discovery, access restrictions and unresolved items in the dated review before advancing coverage.

Run `python -m unittest discover -s tests` for offline tests.

### 5. Style Guide

- Descriptions: ≤120 chars, active voice, technical terms only, no "groundbreaking" / "revolutionary" / "state-of-the-art" unless quantified.
- Categories: use the existing taxonomy; propose new categories via an issue first.
- Dates: ISO 8601 (`YYYY-MM-DD`).

## Code of Conduct

Discuss changes to taxonomy or admission criteria in an issue and include examples.

## License

By contributing, you agree that your contributions are licensed under the Apache 2.0 License.

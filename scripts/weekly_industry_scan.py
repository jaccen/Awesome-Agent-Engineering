#!/usr/bin/env python3
"""Weekly industry trend scan for Agent ecosystem.

Scans GitHub trending (LLM/agent repos), HuggingFace trending models, and
generates a weekly trend report. The JSON retains all deduplicated candidates
returned by the queries. Markdown shows the top 50 repositories and 30 models.
Candidates need review before admission.

Exit 0: complete, no candidates; 10: candidates found; 2: incomplete.
"""
import argparse
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]

# ── GitHub: search trending agent repos via Search API ──────────────────────
GH_API = 'https://api.github.com/search/repositories'


def gh_search(query, sort='stars', per_page=30, fetcher=None):
    fetcher = fetcher or urllib.request.urlopen
    params = {'q': query, 'sort': sort, 'order': 'desc', 'per_page': str(per_page)}
    url = GH_API + '?' + urllib.parse.urlencode(params)
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'Awesome-Agent-Engineering-scan/1.0',
    }
    if token := os.environ.get('GH_TOKEN'):
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(url, headers=headers)
    with fetcher(req, timeout=30) as resp:
        data = json.loads(resp.read())
    if data.get('incomplete_results') or not isinstance(data.get('items'), list):
        raise ValueError('GitHub did not return a complete search response')
    return data['items']


def scan_github_agent_repos(since_days=7, fetcher=None):
    """Find recently updated agent repositories above each star threshold."""
    since = (datetime.now(timezone.utc) - timedelta(days=since_days)).strftime('%Y-%m-%d')
    queries = [
        f'agent LLM pushed:>{since} stars:>50',
        f'multi-agent framework pushed:>{since} stars:>100',
        f'coding agent pushed:>{since} stars:>50',
        f'web agent browser pushed:>{since} stars:>50',
        f'rag agent pushed:>{since} stars:>50',
        f'agent benchmark pushed:>{since} stars:>30',
        f'mcp server pushed:>{since} stars:>30',
    ]
    all_repos = {}
    for q in queries:
        try:
            items = gh_search(q, fetcher=fetcher)
            for item in items:
                all_repos[item['full_name']] = {
                    'name': item['full_name'],
                    'url': item['html_url'],
                    'stars': item['stargazers_count'],
                    'description': (item['description'] or '')[:200],
                    'language': item.get('language') or '',
                    'pushed_at': item['pushed_at'][:10],
                    'topics': item.get('topics', [])[:8],
                }
        except (OSError, ValueError, KeyError) as exc:
            raise ValueError(f'GitHub search failed: {q} ({exc})') from exc
        time.sleep(2)  # GitHub rate limit: 10 req/min for search
    return sorted(all_repos.values(), key=lambda r: r['stars'], reverse=True)


# ── HuggingFace: trending models via API ────────────────────────────────────
HF_API = 'https://huggingface.co/api/models'
HF_TAGS = ('agent', 'tool-use', 'function-calling', 'vla', 'rag', 'reasoning')


def scan_hf_trending(fetcher=None):
    fetcher = fetcher or urllib.request.urlopen
    models_by_id = {}
    for tag in HF_TAGS:
        params = {'sort': 'trendingScore', 'direction': '-1', 'limit': '30', 'filter': tag}
        url = HF_API + '?' + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={'User-Agent': 'Awesome-Agent-Engineering-scan/1.0'})
        try:
            with fetcher(req, timeout=30) as resp:
                models = json.loads(resp.read())
            if not isinstance(models, list):
                raise ValueError('expected a list of models')
        except (OSError, ValueError) as exc:
            raise ValueError(f'Hugging Face search failed for tag {tag!r} ({exc})') from exc
        for m in models:
            model_id = m['id']
            models_by_id[model_id] = {
                'model_id': model_id,
                'url': f'https://huggingface.co/{model_id}',
                'likes': m.get('likes', 0),
                'downloads': m.get('downloads', 0),
                'trending_score': m.get('trendingScore') or 0,
                'tags': [t for t in m.get('tags', []) if not t.startswith('_')][:8],
            }
    return sorted(models_by_id.values(), key=lambda m: (-m['trending_score'], m['model_id']))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'reports/weekly-trending',
                        help='Directory for latest.json and the dated Markdown report')
    output_dir = parser.parse_args(argv).output_dir
    report_date = datetime.now(timezone.utc).date().isoformat()

    try:
        print('[1/2] Scanning recently updated GitHub repositories...')
        gh_repos = scan_github_agent_repos(since_days=7)
        print(f'  Found {len(gh_repos)} repositories')
        print('[2/2] Scanning Hugging Face models by tag...')
        hf_models = scan_hf_trending()
        print(f'  Found {len(hf_models)} models')
    except (OSError, ValueError, KeyError) as exc:
        print(f'[INCOMPLETE] {exc}')
        return 2

    report = {
        'date': report_date,
        'retrieved_at': datetime.now(timezone.utc).isoformat(),
        'github_repos_count': len(gh_repos),
        'hf_models_count': len(hf_models),
        'github_repos': gh_repos,
        'hf_models': hf_models,
        'note': 'Weekly trend candidates for frameworks and startups KBs. Review before admission.',
    }

    # Apply display limits only to the human-readable report.
    lines = [
        f"# Weekly Industry Trend Report — {report_date}", '',
        f'**GitHub repositories:** {len(gh_repos)} | **Hugging Face models:** {len(hf_models)}',
        '',
        'Candidates need review before admission to frameworks.json / startups.json.', '',
        '## Recently updated repositories (top 50 by total stars)', '',
        '| Repo | Stars | Description | Language |',
        '|------|-------|-------------|----------|',
    ]
    for r in gh_repos[:50]:
        desc = r['description'].replace('|', '\\|')[:80]
        lines.append(f"| [{r['name']}]({r['url']}) | {r['stars']} | {desc} | {r['language']} |")
    lines += ['', '## Hugging Face models (top 30 by Hub trending score)', '',
              '| Model | Trending score | Total likes | Downloads | Tags |',
              '|-------|----------------|-------------|-----------|------|']
    for m in hf_models[:30]:
        tags = ', '.join(m['tags'][:4])
        lines.append(
            f"| [{m['model_id']}]({m['url']}) | {m['trending_score']} | "
            f"{m['likes']} | {m['downloads']} | {tags} |"
        )
    lines.append('')

    # Replace the previous snapshot only once both reports have been written.
    pending = None
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile('w', encoding='utf-8', dir=output_dir, delete=False) as tmp:
            pending = Path(tmp.name)
            json.dump(report, tmp, ensure_ascii=False, indent=2)
            tmp.write('\n')
        (output_dir / (report_date + '.md')).write_text('\n'.join(lines) + '\n', encoding='utf-8')
        pending.replace(output_dir / 'latest.json')
    except OSError as exc:
        print(f'[INCOMPLETE] Cannot save report: {exc}')
        return 2
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)
    print(f'\n[COMPLETE] Report saved to {output_dir}/{report_date}.md')
    has_candidates = len(gh_repos) > 0 or len(hf_models) > 0
    return 10 if has_candidates else 0


if __name__ == '__main__':
    raise SystemExit(main())

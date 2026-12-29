#!/usr/bin/env python3
"""Check archived arXiv candidates against official metadata, oldest first.

Exit 0 when all selected records match, 2 on missing or inconsistent evidence.
This script never writes to the knowledge bases or decides admission.
"""
import argparse
import json
import re
import time
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from http.client import HTTPException
from pathlib import Path

if __package__:
    from .daily_arxiv_scan import API, fetch, parse_entries
else:
    from daily_arxiv_scan import API, fetch, parse_entries

ROOT = Path(__file__).resolve().parents[1]
BEIJING = timezone(timedelta(hours=8))
BATCH_SIZE = 50
PAPER = re.compile(
    r'^- \[(.+)\]\(https?://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?\)'
    r'\s+[—-]\s+(\d{4}-\d{2}-\d{2})\b', re.M)


def identifier(value):
    if value is not None and not isinstance(value, str):
        raise ValueError('Invalid arXiv identifier')
    return re.sub(r'v\d+$', '', (value or '').strip().rsplit('/abs/', 1)[-1])


def discover(root, cutoff):
    """Read the daily scanner's dated Markdown archive as well as JSON snapshots."""
    rows = {}
    reports = root / 'reports'
    for folder in (reports / 'arxiv-daily', reports / 'daily-updates'):
        for path in sorted(folder.rglob('*.md')):
            if folder.name == 'daily-updates' and not path.parent.name.endswith('-arxiv'):
                continue
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', path.stem) or path.stem > cutoff:
                continue
            content = path.read_text(encoding='utf-8-sig')
            matches = PAPER.findall(content)
            count = re.search(r'^(\d+) candidates after deduplication', content, re.M)
            if count and int(count[1]) != len(matches):
                raise ValueError(f'{path.name}: candidate count mismatch')
            for title, aid, published in matches:
                rows[aid] = {'id': aid, 'title': title, 'published': published}
        for path in sorted(folder.rglob('*.json')):
            if path.name.startswith('attempt-') or path.name.endswith('-candidate-review.json'):
                continue
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            if not isinstance(data, dict) or 'papers' not in data:
                continue
            if data.get('date', '') > cutoff or data.get('status', 'complete') != 'complete':
                continue
            if 'count' in data and data['count'] != len(data['papers']):
                raise ValueError(f'{path.name}: candidate count mismatch')
            for row in data['papers']:
                aid = identifier(row['id'])
                if not re.fullmatch(r'\d{4}\.\d{4,5}', aid) or not isinstance(row.get('title'), str):
                    raise ValueError(f'{path.name}: invalid discovery record')
                published = row.get('published') or rows.get(aid, {}).get('published', '')
                rows[aid] = {'id': aid, 'title': row['title'], 'published': published}
    if not rows:
        raise ValueError('No archived discovery candidates found through the requested date')
    known = set()
    for name in ('papers', 'methods'):
        data = json.loads((root / f'data/{name}.json').read_text(encoding='utf-8-sig'))
        known.update(identifier(r.get('arxiv_id')) for r in data[name])
    pending = [r for aid, r in rows.items() if aid not in known]
    return len(rows), sorted(pending, key=lambda r: (r['published'] or '9999-12-31', r['id']))


def mismatch(candidate, official, cutoff):
    if not official:
        return 'Identifier missing from official response'
    if not official['title'] or not official['abstract']:
        return 'Incomplete official metadata'
    try:
        published = date.fromisoformat(official['published']).isoformat()
    except ValueError:
        return 'Invalid publication date'
    if published > cutoff:
        return 'Publication date after review cutoff'
    if candidate['published'] and published != candidate['published']:
        return 'Publication date mismatch'
    if ' '.join(candidate['title'].split()).casefold() != official['title'].casefold():
        return 'Title mismatch'
    return None


def review(candidates, cutoff):
    results = []
    for start in range(0, len(candidates), BATCH_SIZE):
        if start:
            time.sleep(3)
        batch = candidates[start:start + BATCH_SIZE]
        query = urllib.parse.urlencode({'id_list': ','.join(r['id'] for r in batch),
                                        'max_results': len(batch)})
        try:
            official = {r['id']: r for r in parse_entries(fetch(API + query))}
            error = None
        except (OSError, HTTPException, ValueError) as exc:
            official, error = {}, f'{type(exc).__name__}: {exc}'
        for row in batch:
            aid = row['id']
            item = official.get(aid)
            reason = error or mismatch(row, item, cutoff)
            results.append({
                'id': aid, 'status': 'unverified' if reason else 'metadata-verified',
                'reason': reason or 'Official metadata matched the discovery record',
                'source': f'https://arxiv.org/abs/{aid}', 'metadata': item,
                'checked_at': datetime.now(timezone.utc).isoformat(),
            })
        if error:
            break
    return results


def save_report(folder, report):
    folder.mkdir(parents=True, exist_ok=True)
    stem = report['review_date'] + '-candidate-review'
    path = folder / (stem + '.json')
    if report['status'] != 'complete' or path.exists():
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        path = folder / f'{stem}-{report["status"]}-{stamp}.json'
    with path.open('x', encoding='utf-8', newline='\n') as output:
        json.dump(report, output, ensure_ascii=False, indent=2)
        output.write('\n')
    return path


def main(argv=None):
    today = datetime.now(BEIJING).date()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date', type=date.fromisoformat, default=today,
                        help='inclusive cutoff YYYY-MM-DD (default: today in Beijing)')
    parser.add_argument('--limit', type=int, help='maximum number of oldest pending candidates')
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'reports/daily-updates')
    args = parser.parse_args(argv)
    if args.date > today:
        parser.error('--date cannot be in the future')
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    cutoff = args.date.isoformat()
    try:
        total, pending = discover(ROOT, cutoff)
        selected = pending[:args.limit]
        results = review(selected, cutoff)
        matched = sum(r['status'] == 'metadata-verified' for r in results)
        complete = matched == len(selected)
        report = {
            'review_date': cutoff, 'review_timezone': 'Asia/Shanghai',
            'status': 'complete' if complete else 'incomplete',
            'scope': 'Selected metadata only. Scope and claims require manual review. No automatic admission.',
            'total_discovered': total, 'already_known': total - len(pending),
            'total_pending': len(pending), 'review_limit': args.limit, 'selected': len(selected),
            'reviewed': len(results), 'metadata_verified': matched, 'results': results,
        }
        path = save_report(args.output_dir, report)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'[INCOMPLETE] {exc}')
        return 2
    print(f'[{report["status"].upper()}] Metadata matched {matched}/{len(selected)} selected '
          f'from {len(pending)} pending. Report: {path}')
    return 0 if complete else 2


if __name__ == '__main__':
    raise SystemExit(main())

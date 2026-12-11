#!/usr/bin/env python3
"""Pinned external research tools; run --help. No host MCP config is modified."""
import argparse
import asyncio
import json
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'integrations/research-tools/tools.lock.json'


def run_nested_bash(argv, **kwargs):
    """Use Git Bash explicitly; Windows searches System32 before PATH."""
    command = [bash_path(), *[str(arg).replace('\\', '/') for arg in argv[1:]]]
    kwargs['check'] = True  # Text extraction failure must not look like success.
    return subprocess.run(command, **kwargs)


def run(argv, **kwargs):
    return subprocess.run([str(a) for a in argv], check=True, **kwargs)


def python_for(source):
    return source / '.venv' / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')


def bash_path():
    if os.environ.get('RESEARCH_BASH'):
        return os.environ['RESEARCH_BASH']
    if os.name == 'nt':
        for parent in [Path(os.environ.get('ProgramFiles', 'C:/Program Files')) / 'Git',
                       Path.home() / 'scoop/apps/git/current']:
            candidate = parent / 'bin/bash.exe'
            if candidate.exists():
                return str(candidate)
    return shutil.which('bash')


def environment(home):
    env = os.environ.copy()
    env.setdefault('ENABLE_BROWSER_FALLBACK', 'false')
    env.setdefault('ENABLE_MEDICAL_TOOLS', 'false')
    # Source position is preferable to biomedical impact/authority ranking for CV/Agent.
    env.setdefault('RANKING_ENABLED', 'false')
    env['PYTHONIOENCODING'] = 'utf-8'
    bins = [str(home / 'research-fetch-skill/.venv' /
                ('Scripts' if os.name == 'nt' else 'bin'))]
    bash = bash_path()
    if bash:
        bins.append(str(Path(bash).parent))
    env['PATH'] = os.pathsep.join(bins + [env.get('PATH', '')])
    return env


def source_for(home, name, lock):
    source = home / name
    if not (source / '.git').is_dir():
        raise ValueError(f'{name}: source missing; run setup')
    actual = subprocess.check_output(['git', '-C', str(source), 'rev-parse', 'HEAD'],
                                     text=True).strip()
    if actual != lock['tools'][name]['commit']:
        raise ValueError(f'{name}: commit differs from tools.lock.json; no automatic checkout')
    dirty = subprocess.check_output(['git', '-C', str(source), 'status', '--porcelain',
                                     '--untracked-files=no'], text=True).strip()
    if dirty:
        raise ValueError(f'{name}: tracked source has local changes; inspect before running')
    return source


def setup(home, lock):
    home.mkdir(parents=True, exist_ok=True)
    for name, spec in lock['tools'].items():
        source = home / name
        if not source.exists():
            run(['git', 'clone', '--no-checkout', spec['url'], source])
            run(['git', '-C', source, 'checkout', '--detach', spec['commit']])
        source = source_for(home, name, lock)
        if spec['runtime'] == 'uv':
            run(['uv', 'sync', '--frozen', '--no-dev', '--python', '3.12'], cwd=source)
        else:
            if not python_for(source).exists():
                run(['uv', 'venv', '--python', '3.12', source / '.venv'])
            run(['uv', 'pip', 'install', '--python', python_for(source),
                 '-r', ROOT / 'integrations/research-tools/fetch-requirements.txt'])


async def mcp_call(tool, arguments):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    server = Path(sys.executable).with_name('scholar-mcp.exe' if os.name == 'nt' else 'scholar-mcp')
    async with stdio_client(StdioServerParameters(command=str(server), env=dict(os.environ))) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            if tool == 'list_tools':
                return (await session.list_tools()).model_dump(mode='json')
            return (await session.call_tool(tool, arguments=arguments)).model_dump(mode='json')


def call_scholar(home, tool, arguments, output, timeout):
    result = subprocess.run([str(python_for(home / 'scholar-mcp')), str(Path(__file__).resolve()),
                             '_mcp', tool, json.dumps(arguments), str(timeout)],
                            env=environment(home), capture_output=True, text=True,
                            encoding='utf-8', timeout=timeout + 15)
    if result.stderr:
        print(result.stderr, file=sys.stderr, end='')
    if output:
        path = Path(output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(result.stdout, encoding='utf-8')
    else:
        print(result.stdout, end='')
    if result.returncode:
        raise subprocess.CalledProcessError(result.returncode, result.args)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '_fetch-paper':
        script = Path(sys.argv[2])
        spec = importlib.util.spec_from_file_location('upstream_research_fetch', script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.subprocess = SimpleNamespace(run=run_nested_bash)
        sys.argv = [str(script), *sys.argv[3:]]
        module.main()
        return 0
    if len(sys.argv) > 1 and sys.argv[1] == '_download':
        from scihub_cli.network.session import BasicSession
        from scihub_cli.sources.arxiv_source import ArxivSource
        from scihub_cli.scihub_dl_refactored import main as download_main
        original = ArxivSource.get_pdf_url

        def canonical_pdf(self, identifier):
            url = original(self, identifier)
            # Preserve source verification; use the canonical arXiv PDF endpoint.
            return url[:-4] if url and url.endswith('.pdf') else url

        ArxivSource.get_pdf_url = canonical_pdf
        get_session = BasicSession._get_session

        def configured_session(self):
            session = get_session(self)
            # The upstream downloader disables environment proxies. Honor the
            # researcher's network configuration without logging its values.
            session.trust_env = os.getenv('RESEARCH_TRUST_ENV', '1') != '0'
            return session

        BasicSession._get_session = configured_session
        sys.argv = [sys.argv[0], *sys.argv[2:]]
        return download_main()
    # Private mode runs in the installed MCP environment, not the caller's Python.
    if len(sys.argv) > 1 and sys.argv[1] == '_mcp':
        result = asyncio.run(asyncio.wait_for(
            mcp_call(sys.argv[2], json.loads(sys.argv[3])), timeout=int(sys.argv[4])))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        structured = result.get('structuredContent') or {}
        return 2 if result.get('isError') or structured.get('status') == 'error' else 0
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tools-home', type=Path,
                        default=Path(os.environ.get('RESEARCH_TOOLS_HOME', str(Path.home() / '.codex/research-tools'))))
    parser.add_argument('--timeout', type=int, default=180, help='Execution timeout in seconds')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('setup')
    sub.add_parser('doctor')
    sub.add_parser('serve-scholar')
    listing = sub.add_parser('list-tools')
    listing.add_argument('--output')
    search = sub.add_parser('search')
    search.add_argument('query')
    search.add_argument('--source', choices=['crossref', 's2', 'pubmed', 'auto'], default='crossref')
    search.add_argument('--limit', type=int, default=10, choices=range(1, 51))
    search.add_argument('--year-start', type=int)
    search.add_argument('--year-end', type=int)
    search.add_argument('--output')
    full = sub.add_parser('fulltext')
    full.add_argument('identifier')
    full.add_argument('--max-chars', type=int, default=50000)
    full.add_argument('--output')
    call = sub.add_parser('call', help='Call any listed scholar tool using a JSON argument file')
    call.add_argument('tool')
    call.add_argument('--arguments', type=Path, required=True)
    call.add_argument('--output')
    download = sub.add_parser('download')
    download.add_argument('input', type=Path, help='One DOI, arXiv ID or URL per line')
    download.add_argument('--output-dir', type=Path, default=ROOT / 'outputs/research/papers')
    download.add_argument('--markdown', action='store_true')
    download.add_argument('--download-deadline', type=int, default=90)
    fetch = sub.add_parser('fetch')
    fetch.add_argument('kind', choices=['paper', 'arxiv', 'webpage', 'pdf-text', 'transcript', 'frames', 'metadata'])
    fetch.add_argument('args', nargs=argparse.REMAINDER, help='Upstream script arguments; see integration README')
    args = parser.parse_args()
    home = args.tools_home.expanduser().resolve()
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    if args.command == 'setup':
        setup(home, lock)
        return 0
    if args.command == 'doctor':
        report = {'tools_home': str(home), 'tools': {},
                  'dependencies': {k: bool(shutil.which(k)) for k in ['uv', 'git', 'pdftotext', 'ffmpeg', 'jq']},
                  'bash': bash_path(), 'unpaywall_email_configured': bool(os.getenv('UNPAYWALL_EMAIL'))}
        for name in lock['tools']:
            try:
                source = source_for(home, name, lock)
                report['tools'][name] = {'source': 'pinned_clean', 'runtime': python_for(source).exists()}
            except ValueError as exc:
                report['tools'][name] = {'error': str(exc)}
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 2 if any('error' in v or not v.get('runtime') for v in report['tools'].values()) else 0
    name = {'download': 'scihub-cli', 'fetch': 'research-fetch-skill'}.get(args.command, 'scholar-mcp')
    source = source_for(home, name, lock)
    if not python_for(source).exists():
        raise ValueError('Runtime missing; run setup')
    if args.command == 'serve-scholar':
        return subprocess.call([str(python_for(source).with_name('scholar-mcp.exe' if os.name == 'nt' else 'scholar-mcp'))], env=environment(home))
    if args.command == 'download':
        argv = [python_for(source), Path(__file__).resolve(), '_download',
                args.input.resolve(), '-o', args.output_dir.resolve(), '--parallel', '2',
                '--download-deadline', str(args.download_deadline)]
        if args.markdown:
            argv.append('--to-md')
        run(argv, env=environment(home), timeout=args.timeout)
    elif args.command == 'fetch':
        names = {'paper': 'scihub_fetch.py', 'arxiv': 'arxiv_fetch.sh', 'webpage': 'webpage_archive.sh',
                 'pdf-text': 'paper_text.sh', 'transcript': 'yt_transcript.sh',
                 'frames': 'yt_frames.sh', 'metadata': 'yt_metadata.sh'}
        script = source / 'scripts' / names[args.kind]
        interpreter = python_for(source) if script.suffix == '.py' else bash_path()
        if not interpreter:
            raise ValueError('Bash missing; install Git Bash/WSL or set RESEARCH_BASH')
        argv = [interpreter, script, *args.args]
        if args.kind == 'paper':
            argv = [interpreter, Path(__file__).resolve(), '_fetch-paper', script, *args.args]
        run(argv, cwd=ROOT, env=environment(home), timeout=args.timeout)
    else:
        arguments = {}
        tool = 'list_tools'
        if args.command == 'search':
            tool = 'search_papers'
            arguments = dict(query=args.query, source=args.source, num_results=args.limit, rerank=False,
                             year_start=args.year_start, year_end=args.year_end)
        elif args.command == 'fulltext':
            tool = 'get_full_text'
            arguments = dict(identifier=args.identifier, max_chars=args.max_chars)
        elif args.command == 'call':
            tool = args.tool
            arguments = json.loads(args.arguments.read_text(encoding='utf-8'))
            if not isinstance(arguments, dict):
                raise ValueError('MCP arguments must be a JSON object')
        call_scholar(home, tool, arguments, args.output, args.timeout)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f'research-tools: {exc}', file=sys.stderr)
        sys.exit(2)

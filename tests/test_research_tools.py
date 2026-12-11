"""Offline checks for pin enforcement and argument forwarding."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/research_tools.py'
spec = importlib.util.spec_from_file_location('research_tools', SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class IntegrationTests(unittest.TestCase):
    def test_nested_bash_uses_explicit_binary_and_propagates_failure(self):
        with patch.object(mod, 'bash_path', return_value='C:/Git/bin/bash.exe'), \
                patch.object(mod.subprocess, 'run') as run:
            mod.run_nested_bash(['bash', 'C:\\scripts\\paper.sh', 'C:\\papers\\test.pdf'], check=False)
        self.assertEqual(run.call_args.args[0], ['C:/Git/bin/bash.exe',
                                               'C:/scripts/paper.sh', 'C:/papers/test.pdf'])
        self.assertTrue(run.call_args.kwargs['check'])

    def test_pin_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'tool/.git').mkdir(parents=True)
            with patch.object(mod.subprocess, 'check_output', return_value='wrong\n'):
                with self.assertRaisesRegex(ValueError, 'commit differs'):
                    mod.source_for(Path(tmp), 'tool', {'tools': {'tool': {'commit': 'expected'}}})

    def test_dirty_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'tool/.git').mkdir(parents=True)
            with patch.object(mod.subprocess, 'check_output', side_effect=['expected\n', ' M file.py\n']):
                with self.assertRaisesRegex(ValueError, 'local changes'):
                    mod.source_for(Path(tmp), 'tool', {'tools': {'tool': {'commit': 'expected'}}})

    def test_search_uses_cv_defaults_and_literal_query(self):
        argv = ['research_tools.py', 'search', 'scene "editing"; $literal', '--limit', '4']
        with (patch.object(sys, 'argv', argv), patch.object(mod, 'source_for', return_value=Path('.')),
              patch.object(mod, 'python_for', return_value=SCRIPT), patch.object(mod, 'call_scholar') as call):
            mod.main()
        arguments = call.call_args.args[2]
        self.assertEqual(arguments['query'], argv[2])
        self.assertEqual(arguments['source'], 'crossref')
        self.assertFalse(arguments['rerank'])
        self.assertEqual(arguments['num_results'], 4)

    def test_missing_runtime_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, str(SCRIPT), '--tools-home', tmp, 'doctor'],
                                    capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(result.returncode, 2)
            report = json.loads(result.stdout)
            self.assertTrue(all('error' in row for row in report['tools'].values()))

    def test_failed_mcp_call_preserves_error_and_fails(self):
        result = subprocess.CompletedProcess([], 2, '{"isError":true}', 'failure')
        with patch.object(mod.subprocess, 'run', return_value=result):
            with self.assertRaises(subprocess.CalledProcessError):
                mod.call_scholar(Path('.'), 'search_papers', {}, None, 2)


if __name__ == '__main__':
    unittest.main()

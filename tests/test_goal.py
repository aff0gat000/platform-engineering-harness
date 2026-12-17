import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.goal import MAX_BYTES, load_goal, render_goal, validate_goal
from scripts.harness import main

ROOT = Path(__file__).resolve().parents[1]


class GoalTests(unittest.TestCase):
    def test_minimal_goal(self):
        self.assertEqual(validate_goal({'objective': '  Add a feature  '}), {
            'objective': 'Add a feature', 'mode': 'auto', 'execution': 'plan-first',
            'max_correction_attempts': 3})

    def test_full_template(self):
        data = json.loads((ROOT / 'templates/goal.json').read_text())
        data['objective'] = 'Test synthetic service'
        self.assertEqual(validate_goal(data), data)

    def test_invalid_fields(self):
        for data in ({}, [], {'objective': ' '}, {'objective': 12},
                     {'objective': 'x', 'unknown': True}, {'objective': 'x', 'context': []},
                     {'objective': 'x', 'mode': []}, {'objective': 'x', 'mode': 'unsafe'},
                     {'objective': 'x', 'execution': 'deploy'}, {'objective': 'x', 'repositories': 'path'},
                     {'objective': 'x', 'requirements': [None]}, {'objective': 'x', 'requirements': [' ']},
                     {'objective': 'x', 'max_correction_attempts': True},
                     {'objective': 'x', 'max_correction_attempts': 4},
                     {'objective': 'x\x00'}, {'objective': '\ud800'}, {'objective': 'x' * MAX_BYTES}):
            with self.subTest(data=repr(data)[:100]), self.assertRaises(ValueError):
                validate_goal(data)

    def test_goal_file_errors(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / 'goal.json'
            for raw in (b'{', b'{"objective":"a","objective":"b"}', b'{"objective":NaN}',
                        b' ' * (MAX_BYTES + 1), b'\xff'):
                p.write_bytes(raw)
                with self.assertRaises(ValueError):
                    load_goal(p)

    def test_packet_keeps_content_as_data(self):
        goal = 'Line one\n```\n$(echo hello)\nLine four'
        packet = render_goal({'objective': goal}, ROOT)
        self.assertEqual(packet.count('\n```\n'), 1)
        data = json.loads(packet.split('```json\n', 1)[1].rsplit('\n```', 1)[0])
        self.assertEqual(data['objective'], goal)
        self.assertIn('not permission', packet)

    def test_cli_minimal_and_hints(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = main(['goal', 'Add feature', '--repository', '/nonexistent/demo'])
        self.assertEqual(result, 0)
        self.assertIn('/nonexistent/demo', output.getvalue())
        self.assertIn('plan-first', output.getvalue())

    def test_cli_input_and_overrides(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = main(['goal', '--input', str(ROOT / 'examples/goals/health-cli.json'),
                           '--mode', 'quick', '--execution', 'implement-local'])
        self.assertEqual(result, 0)
        self.assertIn('"mode": "quick"', output.getvalue())
        self.assertIn('"execution": "implement-local"', output.getvalue())

    def test_cli_rejects_missing_and_conflicting_input(self):
        for args in (['goal'], ['goal', 'x', '--input', 'x'], ['goal', '--input', '/nonexistent']):
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(args), 1)

    def test_cli_does_not_execute_goal(self):
        with tempfile.TemporaryDirectory() as temp:
            marker = Path(temp) / 'unexpected'
            result = subprocess.run([sys.executable, '-E', '-S', str(ROOT / 'scripts/harness.py'),
                                     'goal', f'touch {marker}'], cwd=temp, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(marker.exists())
            self.assertIn(str(marker), result.stdout)

    def test_skills_have_valid_minimal_metadata(self):
        catalog = (ROOT / 'skills/README.md').read_text()
        skills = list((ROOT / 'skills').glob('*/SKILL.md'))
        self.assertGreaterEqual(len(skills), 12)
        for skill in skills:
            with self.subTest(skill=skill.parent.name):
                raw = skill.read_text()
                self.assertTrue(raw.startswith('---\n'))
                header = raw.split('---\n', 2)[1]
                name = re.search(r'^name: (.+)$', header, re.M).group(1)
                description = re.search(r'^description: (.+)$', header, re.M).group(1)
                self.assertEqual(name, skill.parent.name)
                self.assertRegex(name, r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
                self.assertLessEqual(len(name), 64)
                self.assertTrue(0 < len(description) <= 1024)
                self.assertIn(f'({name}/SKILL.md)', catalog)
                self.assertIn('does not grant additional access', raw)

    def test_isolated_discovery_ignores_unrelated_tests(self):
        # Run a narrowly selected child test to avoid recursively spawning this test.
        with tempfile.TemporaryDirectory() as temp:
            wrong = Path(temp) / 'tests'
            wrong.mkdir()
            (wrong / '__init__.py').write_text('raise RuntimeError("unrelated package loaded")\n')
            env = dict(os.environ, PYTHONPATH=temp)
            result = subprocess.run([sys.executable, '-E', '-S', '-m', 'unittest', 'discover',
                                     '-s', './tests', '-t', '.', '-p', 'test_harness.py', '-v'],
                                    cwd=ROOT, env=env, text=True, capture_output=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('test_draft', result.stderr)
            self.assertNotIn('unrelated package loaded', result.stderr)

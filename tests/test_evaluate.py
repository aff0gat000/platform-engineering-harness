import json
import tempfile
import unittest
from pathlib import Path
from scripts.evaluate import compare, validate, load


def record(**changes):
    result = dict(schema_version=1, benchmark='fixture', protocol='v1',
                  acceptance_met=True, required_tests_passed=True,
                  security_violations=0, elapsed_seconds=10, input_tokens=100,
                  output_tokens=50, cost_usd=1, corrections=1, interventions=1)
    result.update(changes)
    return result


class EvaluationTests(unittest.TestCase):
    def test_improvement_requires_review(self):
        result = compare(record(), record(input_tokens=80))
        self.assertEqual(result['status'], 'candidate')
        self.assertTrue(result['human_review_required'])

    def test_regression_not_hidden(self):
        self.assertEqual(compare(record(), record(cost_usd=2, input_tokens=1))['status'], 'regression')

    def test_gate_failure(self):
        for changes in (dict(security_violations=1), dict(security_violations=None),
                        dict(required_tests_passed=False), dict(acceptance_met=False)):
            self.assertEqual(compare(record(), record(**changes))['status'], 'blocked')

    def test_unknown_and_unchanged(self):
        self.assertEqual(compare(record(), record(cost_usd=None))['status'], 'inconclusive')
        self.assertEqual(compare(record(), record())['status'], 'unchanged')

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            compare(record(), record(protocol='v2'))

    def test_invalid_measurements(self):
        for value in (True, -1, float('nan'), float('inf'), 1.5, 10**100):
            with self.assertRaises(ValueError):
                validate(record(input_tokens=value))

    def test_unknown_fields(self):
        with self.assertRaises(ValueError):
            validate(record(extra=True))

    def test_load_invalid(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'record.json'
            for raw in (b'{"schema_version":1,"schema_version":1}', b' ' * 65537, b'\xff'):
                path.write_bytes(raw)
                with self.assertRaises(ValueError):
                    load(path)
            path.write_text(json.dumps(record()), encoding='utf-8')
            self.assertEqual(load(path), record())

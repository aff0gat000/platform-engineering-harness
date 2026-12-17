import json
import tempfile
import unittest
from pathlib import Path
from scripts.harness import check_workspace, init_workspace, local_ref, main


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'project'
        init_workspace(self.root)
        self.ledger = self.root / 'evidence.json'

    def mutate(self, callback):
        data = json.loads(self.ledger.read_text())
        callback(data)
        self.ledger.write_text(json.dumps(data))

    def test_draft(self):
        self.assertEqual(check_workspace(self.root), [])
        self.assertTrue(check_workspace(self.root, ready=True))

    def test_no_overwrite(self):
        before = self.ledger.read_bytes()
        with self.assertRaises(ValueError):
            init_workspace(self.root)
        self.assertEqual(self.ledger.read_bytes(), before)

    def test_init_refuses_symlink(self):
        link = self.root.parent / 'link'
        link.symlink_to(self.root.parent / 'missing')
        with self.assertRaises(ValueError):
            init_workspace(link)

    def test_duplicate_requirement(self):
        self.mutate(lambda d: d['requirements'].append(d['requirements'][0]))
        self.assertTrue(any('duplicate' in x for x in check_workspace(self.root)))

    def test_verified_without_evidence(self):
        self.mutate(lambda d: d['requirements'][0].update(status='verified'))
        self.assertTrue(any('requires evidence' in x for x in check_workspace(self.root)))

    def test_malformed_json(self):
        self.ledger.write_text('{')
        self.assertTrue(check_workspace(self.root))

    def test_duplicate_json_key(self):
        self.ledger.write_text('{"project":"one","project":"two"}')
        self.assertTrue(check_workspace(self.root))

    def test_nonfinite_json_constant(self):
        raw = self.ledger.read_text().replace('"schema_version": 1', '"schema_version": NaN')
        self.ledger.write_text(raw)
        self.assertTrue(check_workspace(self.root))

    def test_overlong_reference(self):
        self.assertFalse(local_ref(self.root, 'x' * 5000))

    def test_wrong_schema_type(self):
        self.mutate(lambda d: d.update(schema_version=True))
        self.assertTrue(check_workspace(self.root))

    def test_missing_document(self):
        (self.root / 'security.md').unlink()
        self.assertTrue(check_workspace(self.root))

    def test_unsafe_references(self):
        outside = self.root.parent / 'outside.txt'
        outside.write_text('synthetic')
        (self.root / 'link').symlink_to(outside)
        for ref in ('../outside.txt', str(outside), 'link', 'missing', 'https://example.com', 'C:\\file', None, ''):
            with self.subTest(ref=ref):
                self.assertFalse(local_ref(self.root, ref))
        self.assertTrue(local_ref(self.root, 'review.md'))

    def test_ready_with_valid_structure(self):
        self.make_reviewable()
        self.assertEqual(check_workspace(self.root, ready=True), [])

    def test_failed_evidence_rejected(self):
        self.make_reviewable()
        self.mutate(lambda d: d['requirements'][0]['evidence'][0].update(result='fail'))
        self.assertTrue(check_workspace(self.root, ready=True))

    def test_unsafe_evidence_rejected(self):
        self.make_reviewable()
        self.mutate(lambda d: d['requirements'][0]['evidence'][0].update(ref='../outside'))
        self.assertTrue(check_workspace(self.root, ready=True))

    def test_cli_exit_codes(self):
        self.assertEqual(main(['check', str(self.root)]), 0)
        self.assertEqual(main(['check', str(self.root), '--ready']), 1)

    def make_reviewable(self):
        (self.root / 'result.txt').write_text('synthetic result')
        def update(d):
            d.update(state='reviewable', review_ref='review.md')
            d['requirements'][0].update(status='verified', evidence=[{
                'command': 'example command', 'expected': 'success', 'observed': 'success',
                'environment': 'test fixture', 'revision': 'fixture', 'ref': 'result.txt', 'result': 'pass'
            }])
        self.mutate(update)


if __name__ == '__main__':
    unittest.main()

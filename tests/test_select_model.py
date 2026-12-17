import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from select_model import MAX_CATALOG_BYTES, load_catalog, select


class ModelSelectionTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "examples/model-catalog.json").read_text())

    def choose(self, **kwargs):
        options = dict(task="implementation", risk="standard", input_tokens=10000,
                       output_tokens=2000, budget=0.10)
        options.update(kwargs)
        return select(self.catalog, **options)["recommendation"]

    def test_cost_aware(self):
        self.assertEqual(self.choose()["id"], "example-balanced")

    def test_critical(self):
        self.assertEqual(self.choose(risk="critical")["id"], "example-advanced")

    def test_budget(self):
        self.assertIsNone(self.choose(budget=0.001))

    def test_manual(self):
        self.assertEqual(self.choose(manual="example-advanced")["id"], "example-advanced")
        self.assertIsNone(self.choose(manual="example-economy"))
        self.assertIsNone(self.choose(manual="unknown"))

    def test_unapproved(self):
        self.catalog[1]["approved"] = False
        self.assertEqual(self.choose()["id"], "example-advanced")

    def test_context_limit(self):
        self.assertIsNone(self.choose(input_tokens=200000))

    def test_unknown_quality_and_price(self):
        self.catalog[1]["success_rates"] = {}
        del self.catalog[2]["output_usd_per_million"]
        self.assertIsNone(self.choose())

    def test_invalid_budget(self):
        with self.assertRaises(ValueError):
            self.choose(budget=float("nan"))

    def test_catalog_rejects_duplicate_keys_and_nonfinite_constants(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.json"
            for raw in ('[{"approved": false, "approved": true}]', '[NaN]', '[Infinity]'):
                with self.subTest(raw=raw):
                    path.write_text(raw)
                    with self.assertRaises(ValueError):
                        load_catalog(path)

    def test_catalog_size_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.json"
            path.write_bytes(b" " * (MAX_CATALOG_BYTES + 1))
            with self.assertRaises(ValueError):
                load_catalog(path)

    def test_nonfinite_cost_per_success_is_excluded(self):
        self.catalog = [self.catalog[1]]
        self.catalog[0].update(input_usd_per_million=1e308, output_usd_per_million=0,
                               context_tokens=1_000_002, max_output_tokens=2,
                               success_rates={"implementation": 0.01})
        # A finite attempt cost can still yield an infinite cost per success.
        self.assertIsNone(self.choose(input_tokens=1_000_000, output_tokens=1,
                                      budget=1e308, quality=0.01))

    def test_invalid_manual_id(self):
        with self.assertRaises(ValueError):
            self.choose(manual=" ")

    def test_quality_threshold(self):
        self.assertEqual(self.choose(quality=0.97)["id"], "example-advanced")


if __name__ == "__main__":
    unittest.main()

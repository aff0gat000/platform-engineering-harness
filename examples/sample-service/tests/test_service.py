import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('sample_service', Path(__file__).resolve().parents[1] / 'service.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)


class ServiceTests(unittest.TestCase):
    def test_status(self):
        self.assertEqual(service.status(), {'status': 'ok'})

    def test_no_extra_fields(self):
        self.assertEqual(set(service.status()), {'status'})

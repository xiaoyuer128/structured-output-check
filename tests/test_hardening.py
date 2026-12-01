import tempfile
from pathlib import Path
import unittest
import test_validate

class Hardening(unittest.TestCase):
    run_case = test_validate.ValidationTests.run_case
    def test_surrogate(self):
        self.assertEqual(self.run_case('"\\ud800"', {})[0], 1)
        self.assertEqual(self.run_case('"\\ud83d\\ude00"', {})[0], 0)
    def test_large_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'large.json';p.write_bytes(b' '*2097153)
            with self.assertRaises(ValueError):test_validate.validator.load(p)

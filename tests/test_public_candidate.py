# SPDX-License-Identifier: GPL-2.0-only
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_public_candidate import candidate_is_valid
from test_validate import catalog

class CandidateTests(unittest.TestCase):
    def test_accepts_only_single_public_shape(self):
        record = catalog()["reports"][0]
        self.assertTrue(candidate_is_valid(record))
        self.assertFalse(candidate_is_valid(catalog()))
        self.assertFalse(candidate_is_valid(None))

    def test_rejects_private_fields_and_unapproved_editorial_states(self):
        for field in ("receipt", "contact", "raw_report", "private_notes", "approved"):
            with self.subTest(field=field):
                record = copy.deepcopy(catalog()["reports"][0])
                record[field] = "synthetic"
                self.assertFalse(candidate_is_valid(record))
        record = catalog()["reports"][0]
        record["status"] = "recibido"
        self.assertFalse(candidate_is_valid(record))

    def test_cli_does_not_echo_private_values_or_mutate_input_or_catalog(self):
        public_catalog = ROOT / "site/data/reports.json"
        original = public_catalog.read_bytes()
        self.assertEqual(json.loads(original)["reports"], [])
        with tempfile.TemporaryDirectory() as directory:
            f = Path(directory) / "candidate.json"
            data = catalog()["reports"][0]
            data["private_notes"] = "SYNTHETIC_PRIVATE_MARKER"
            f.write_text(json.dumps(data), encoding="utf-8")
            before = f.read_bytes()
            result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_public_candidate.py"), str(f)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertNotIn("SYNTHETIC_PRIVATE_MARKER", result.stdout + result.stderr)
            self.assertEqual(f.read_bytes(), before)
        self.assertEqual(public_catalog.read_bytes(), original)

if __name__ == "__main__":
    unittest.main()

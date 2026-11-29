import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from scripts.trust_gate import REQUIRED, missing_files

class TrustGateTests(unittest.TestCase):
    def test_missing_and_present(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(missing_files(root), list(REQUIRED))
            for name in REQUIRED:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(missing_files(root), [])
            (root / REQUIRED[0]).unlink()
            self.assertEqual(missing_files(root), [REQUIRED[0]])

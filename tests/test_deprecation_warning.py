"""Final release 2.1.1: importing supernovacontroller warns that it is deprecated.

No device needed. Run: python -m unittest tests.test_deprecation_warning
"""
import subprocess
import sys
import unittest


class TestDeprecationWarning(unittest.TestCase):
    def test_import_warns_without_any_filter(self):
        # Fresh interpreter, default warning filters: the user's view.
        r = subprocess.run([sys.executable, "-c", "import supernovacontroller"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("FutureWarning", r.stderr)
        self.assertIn("pycosmicsdk", r.stderr)
        self.assertIn("migration.html", r.stderr)


if __name__ == "__main__":
    unittest.main()

"""Regression tests for ISO-week calendar versioning."""
import unittest

from calver import release_notes, validate_calver


class CalVerTests(unittest.TestCase):
    def test_valid(self):
        for v in ("2026.53.0", "2026.53.1", "2027.01.0", "2020.53.12"):
            with self.subTest(v=v):
                self.assertEqual(len(validate_calver(v)), 3)

    def test_invalid(self):
        for v in ("0.1.0", "2026.1.0", "2027.53.0", "2026.00.0", "2026.54.0", "2026.53.01", "2026.53.-1", "2026.53.0-rc"):
            with self.subTest(v=v), self.assertRaises(ValueError):
                validate_calver(v)

    def test_year_boundary(self):
        changelog = "## [2026.53.0] - 2027-01-01\n- New edition.\n\n## [2026.52.0] - 2026-12-22\n- Older edition."
        self.assertIn("New edition", release_notes("2026.53.0", changelog))
        self.assertNotIn("Older edition", release_notes("2026.53.0", changelog))
        with self.assertRaises(ValueError):
            release_notes("2026.53.0", "## [2026.53.0] - 2027-01-04\n- Wrong week.")
        with self.assertRaises(ValueError):
            release_notes("2026.53.0", "")

if __name__ == "__main__":
    unittest.main()

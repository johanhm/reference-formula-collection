"""Regression tests for source-to-printed-page reference resolution."""
import json
import unittest

from refresh_index import CATALOG, build_index, reference_page

class ReferenceIndexTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        self.index = build_index(self.catalog)
        self.chapters = {c["number"]: c for p in self.catalog["parts"] for c in p["chapters"]}

    def check_ref(self, chapter, ref, expected_stem):
        c = self.chapters[chapter]
        page = reference_page(c, ref)
        source = c["pages"][page-c["page_start"]]
        self.assertTrue(source.endswith(f"/{expected_stem}.typ"), (ref, source))

    def test_reference_conventions(self):
        for args in [
            (1, "01.01", "relations"),
            (2, "02B", "base-unit-definitions"),
            (7, "07.18", "tensors"),
            (10, "10.02.07", "page-02"),
            (19, "19/fatigue-fracture/07", "fatigue-fracture"),
            (30, "30B-03", "30b"),
            (34, "34.13", "supplement"),
            (41, "41.03.01", "supplement-02"),
            (43, "43.03", "constants"),
            (43, "43.08", "conversions"),
        ]:
            with self.subTest(reference=args[1]):
                self.check_ref(*args)

    def test_index_locations_are_current(self):
        end = self.chapters[45]["page_start"]
        for page in self.index["pages"]:
            for entry in page["left"] + page["right"]:
                self.assertTrue(entry["locations"])
                self.assertEqual(entry["locations"], sorted(set(entry["locations"])))
                self.assertTrue(all(2 <= n < end for n in entry["locations"]))

    def test_unresolved_reference_fails(self):
        with self.assertRaises(ValueError):
            reference_page(self.chapters[19], "19/does-not-exist/07")

if __name__ == "__main__":
    unittest.main()

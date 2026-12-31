"""Regression tests for source-to-printed-page reference resolution."""
import unittest

from catalog_data import load_catalog
from refresh_index import CATALOG, build_index, reference_page


class ReferenceIndexTest(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = load_catalog(CATALOG)
        self.index = build_index(self.catalog)
        self.chapters = {c["number"]: c for p in self.catalog["parts"] for c in p["chapters"]}

    def check_ref(self, chapter: int, ref: str, expected_stem: str) -> None:
        c = self.chapters[chapter]
        page = reference_page(c, ref)
        start = c["page_start"]
        assert start is not None
        source = c["pages"][page-start]
        self.assertTrue(source.endswith(f"/{expected_stem}.typ"), (ref, source))

    def test_reference_conventions(self):
        for args in [
            (1, "01B-03", "relations"),
            (2, "02B", "base-unit-definitions"),
            (3, "03E", "symbol-greek"),
            (7, "07C-02", "tensors"),
            (19, "19B-06", "fatigue-fracture"),
            (30, "30B-03", "30b"),
            (30, "30R4-05", "component-engineering-04"),
            (44, "44C-01", "observable-universe"),
            (59, "59A-01", "constants"),
            (62, "62E-01", "laws"),
        ]:
            with self.subTest(reference=args[1]):
                self.check_ref(*args)

    def test_index_locations_are_current(self):
        end = self.chapters[max(self.chapters)]["page_start"]
        assert end is not None
        for page in self.index["pages"]:
            for entry in page["left"] + page["right"]:
                self.assertTrue(entry["locations"])
                self.assertEqual(entry["locations"], sorted(set(entry["locations"])))
                self.assertTrue(all(2 <= n < end for n in entry["locations"]))

    def test_unresolved_reference_fails(self):
        for ref in ("19B-99", "19Z-01", "19Z", "19.07"):
            with self.subTest(reference=ref), self.assertRaises(ValueError):
                reference_page(self.chapters[19], ref)

if __name__ == "__main__":
    unittest.main()

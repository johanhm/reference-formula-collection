"""Generate the printable canonical term index and calculate chapter page ranges."""
import argparse
import json
import math
import re
import unicodedata
from collections import defaultdict
from functools import cache
from pathlib import Path

from catalog_data import (
    Catalog,
    Chapter,
    Index,
    IndexEntry,
    IndexPage,
    LocatedTerm,
    Term,
    load_catalog,
)

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"
INDEX = ROOT / "src/appendices/index.json"

def key(s: str) -> str:
    return unicodedata.normalize("NFKC",s).strip().casefold()

# Preserve genuinely different meanings instead of conflating homonyms.
def disambiguate(term: Term, chapter: int) -> str:
    t = key(term["term"])
    if t == "activity":
        return "Activity (chemistry)" if chapter == 34 else "Activity (radioactivity)" if chapter == 38 else term["term"]
    if t == "residual":
        return "Residual (measurement)" if chapter == 41 else "Residual (numerical solution)" if chapter == 14 else term["term"]
    return term["term"]

def canonical(candidates: list[LocatedTerm]) -> IndexEntry:
    # Normally the first dependency-ordered definition is canonical.
    candidates.sort(key=lambda t:(t["chapter"],t["ref"]))
    t=candidates[0]
    # The general problem-level definition is appropriate beyond matrices.
    if key(t["term"])=="condition number":
        t=next((x for x in candidates if x["chapter"]==14),t)
    symbol = t.get("symbol", "")
    locations = sorted({x["page"] for x in candidates})
    return {
        "term":t["term"],"symbol": symbol if symbol not in ("—","-","–") else "",
        "definition":t["definition"],"refs":list(dict.fromkeys(t["ref"] for t in candidates)),
        "locations": locations,
        "chapters":list(dict.fromkeys(t["chapter"] for t in candidates)),
        "page_start": locations[0],
    }

COLUMN = 262  # usable column height, mm

def lines(text: str, points: float, width: float) -> int:
    """Estimate the printed lines of proportional type; width in mm."""
    em = sum(.29 if c in " iljtfI.,;:'’|()[]/·" else .84 if c in "mwMWΣ—⇒" else .66 if c.isupper() or c.isdigit() and points > 9 else .5 for c in text)
    return max(1, math.ceil(em * points * .3528 * 1.05 / width))

def height(t: IndexEntry) -> float:
    """Printed height of one entry in mm: title, definition, rule and gaps."""
    title = lines(t["term"] + " " + t["symbol"], 9.6, 80 - 4 * len(t["locations"]))
    return 7.25 + 3.3 * (title - 1) + 3.05 * (lines(t["definition"], 8.6, 93) - 1)


@cache
def sheet_code(path: str) -> tuple[str, str]:
    """Return the sheet code printed in the page header, for example 30R4."""
    body = (ROOT / path).read_text(encoding="utf-8")
    header = re.search(r'#page-header\(\s*"[^"]*"\s*,\s*"[^"]*"\s*,\s*"([^"]+)"', body)
    return header.group(1) if header else "", body


def reference_page(chapter: Chapter, ref: str) -> int:
    """Resolve a glossary reference to its printed page.

    A reference is a sheet code (03E) or a sheet code with a panel (30R4-05).
    The panel must exist on that sheet, so renamed or removed panels fail here.
    """
    code, _, panel = ref.partition("-")
    found = [i for i, path in enumerate(chapter["pages"])
             if (sheet := sheet_code(path))[0] == code and (not panel or f'"{ref}"' in sheet[1])]
    if len(found) == 1:
        start = chapter["page_start"]
        if start is not None:
            return start + found[0]
    raise ValueError(f"Unresolved glossary location {ref!r} in chapter {chapter['number']}; candidates={found}")


def build_index(catalog: Catalog) -> Index:
    chapters = [c for p in catalog["parts"] for c in p["chapters"]]
    start = 2  # Contents is one opening page; all authored sheets are one page.
    for c in chapters:
        if c["status"] == "planned":
            c["page_start"] = None
            c["page_count"] = 0
        else:
            c["page_start"] = start
            c["page_count"] = len(c["pages"])
            start += c["page_count"]
    groups: defaultdict[str, list[LocatedTerm]] = defaultdict(list)
    for c in chapters:
        for term in c.get("terms",[]):
            t: LocatedTerm = {**term,"chapter":c["number"],"page":reference_page(c, term["ref"])}
            t["term"]=disambiguate(t,c["number"])
            groups[key(t["term"])].append(t)
    entries=[canonical(v) for _,v in sorted(groups.items())]
    cols: list[list[IndexEntry]] = []
    col: list[IndexEntry] = []
    used = 0.0
    for entry in entries:
        h=height(entry)
        if col and used+h>COLUMN:
            cols.append(col);col=[];used=0
        col.append(entry);used+=h
    if col:cols.append(col)
    pages: list[IndexPage] = [{"left":cols[i],"right":cols[i+1] if i+1<len(cols) else []} for i in range(0,len(cols),2)]
    glossary = chapters[-1]  # The alphabetical index always closes the book.
    glossary["page_count"] = len(pages)
    return {"schema_version":1,"term_count":len(entries),"pages":pages}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Verify catalog page ranges and index without changing files")
    args=parser.parse_args()
    catalog=load_catalog(CATALOG)
    index=build_index(catalog)
    cat_text=json.dumps(catalog,indent=2,ensure_ascii=False)+"\n"
    index_text=json.dumps(index,indent=2,ensure_ascii=False)+"\n"
    if args.check:
        assert CATALOG.read_text(encoding="utf-8")==cat_text,"Chapter page range data outdated"
        assert INDEX.read_text(encoding="utf-8")==index_text,"Terminology index outdated"
    else:
        CATALOG.write_text(cat_text,encoding="utf-8")
        INDEX.write_text(index_text,encoding="utf-8")
    print(f"{index['term_count']} canonical terms on {len(index['pages'])} glossary pages")
if __name__=="__main__":main()

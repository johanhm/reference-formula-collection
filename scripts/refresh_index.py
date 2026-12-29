"""Generate the printable canonical term index and calculate chapter page ranges."""
from collections import defaultdict
from pathlib import Path
import argparse, json, math, re, unicodedata

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"
INDEX = ROOT / "src/appendices/index.json"

def key(s):
    return unicodedata.normalize("NFKC",s).strip().casefold()

# Preserve genuinely different meanings instead of conflating homonyms.
def disambiguate(term, chapter):
    t = key(term["term"])
    if t == "activity":
        return "Activity (chemistry)" if chapter == 34 else "Activity (radioactivity)" if chapter == 38 else term["term"]
    if t == "residual":
        return "Residual (measurement)" if chapter == 41 else "Residual (numerical solution)" if chapter == 14 else term["term"]
    return term["term"]

def canonical(candidates):
    # Normally the first dependency-ordered definition is canonical.
    candidates.sort(key=lambda t:(t["chapter"],t["ref"]))
    t=candidates[0]
    # The general problem-level definition is appropriate beyond matrices.
    if key(t["term"])=="condition number":
        t=next((x for x in candidates if x["chapter"]==14),t)
    return {
        "term":t["term"],"symbol": t.get("symbol","") if t.get("symbol") not in ("—","-","–") else "",
        "definition":t["definition"],"refs":list(dict.fromkeys(t["ref"] for t in candidates)),
        "locations":sorted(set(x["page"] for x in candidates)),
        "chapters":list(dict.fromkeys(t["chapter"] for t in candidates)),
    }

def height(t):
    # Conservative mm estimate: title + one line reference + wrapped body + rule/gaps.
    title_lines=max(1,math.ceil((len(t["term"])+len(t["symbol"])+2)/48))
    body_lines=max(1,math.ceil(len(t["definition"])/64))
    ref_lines=max(1,math.ceil((len(" · ".join(str(p) for p in t["locations"]))+9)/82))
    return 3.8*title_lines+3.45*body_lines+2.7*ref_lines+2.05

def reference_page(chapter, ref):
    """Resolve source identifiers to their actual printed sheet, not chapter start.

    Historic catalogue identifiers may be chapter.panel, sheet.panel,
    sheet-panel, or chapter/filename/panel. The PDF deliberately displays
    only a uniform page-number link, so these internal conventions stay internal.
    """
    pages = [(ROOT / path).read_text(encoding="utf-8") for path in chapter["pages"]]
    if len(pages) == 1:
        return chapter["page_start"]
    candidates = []
    for i, (path, body) in enumerate(zip(chapter["pages"], pages)):
        stem = Path(path).stem
        header = re.search(r'#page-header\(\s*"[^"]*"\s*,\s*"[^"]*"\s*,\s*"([^"]+)"', body)
        code = header.group(1) if header else ""
        if f'"{ref}"' in body or (code and (ref == code or ref.startswith(code + "-") or ref.startswith(code + ".")) and code != f"{chapter['number']:02d}"):
            candidates.append(i)
        elif "/" in ref and ref.split("/")[1] == stem:
            candidates.append(i)
    candidates = sorted(set(candidates))
    if len(candidates) == 1:
        return chapter["page_start"] + candidates[0]
    # Some original sheets display only local panel numbers; their catalogue
    # references retain the chapter prefix. Constants 43.01–04 are one table.
    m = re.fullmatch(r"(\d{2})\.(\d{2})", ref)
    if m:
        n = int(m[2])
        if chapter["number"] == 43 and 1 <= n <= 4:
            return chapter["page_start"]
        if 34 <= chapter["number"] <= 44 and 1 <= n <= 8:
            return chapter["page_start"]
    raise ValueError(f"Unresolved glossary location {ref!r} in chapter {chapter['number']}; candidates={candidates}")


def build_index(catalog):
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
    groups=defaultdict(list)
    for c in chapters:
        for term in c.get("terms",[]):
            t={**term,"chapter":c["number"],"page":reference_page(c, term["ref"])}
            t["term"]=disambiguate(t,c["number"])
            groups[key(t["term"])].append(t)
    entries=[canonical(v) for _,v in sorted(groups.items())]
    cols=[]; col=[]; used=0
    for t in entries:
        h=height(t)
        if col and used+h>334:
            cols.append(col);col=[];used=0
        col.append(t);used+=h
    if col:cols.append(col)
    pages=[{"left":cols[i],"right":cols[i+1] if i+1<len(cols) else []} for i in range(0,len(cols),2)]
    glossary = next(c for c in chapters if c["number"] == 45)
    glossary["page_count"] = len(pages)
    for t in entries:
        t["page_start"] = t["locations"][0]
    return {"schema_version":1,"term_count":len(entries),"pages":pages}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Verify catalog page ranges and index without changing files")
    args=parser.parse_args()
    catalog=json.loads(CATALOG.read_text(encoding="utf-8"))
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

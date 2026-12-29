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
        "chapters":list(dict.fromkeys(t["chapter"] for t in candidates)),
    }

def height(t):
    # Conservative mm estimate: title + one line reference + wrapped body + rule/gaps.
    title_lines=max(1,math.ceil((len(t["term"])+len(t["symbol"])+2)/48))
    body_lines=max(1,math.ceil(len(t["definition"])/64))
    ref_lines=max(1,math.ceil((len(" · ".join(t["refs"]))+9)/82))
    return 3.8*title_lines+3.45*body_lines+2.7*ref_lines+2.05

def build_index(catalog):
    chapters = [c for p in catalog["parts"] for c in p["chapters"]]
    groups=defaultdict(list)
    for c in chapters:
        for term in c.get("terms",[]):
            t={**term,"chapter":c["number"]}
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
    start=2 # Contents & coverage is one opening page.
    for c in chapters:
        if c["status"]=="planned":
            c["page_start"]=None;c["page_count"]=0
        else:
            c["page_start"]=start
            count=len(c["pages"]) if c["number"]!=45 else len(pages)
            c["page_count"]=count
            start+=count
    lookup={c["number"]:c["page_start"] for c in chapters if c["page_start"] is not None}
    for t in entries:
        t["page_start"]=lookup[t["chapters"][0]]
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

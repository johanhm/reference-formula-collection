"""Validate the ordered chapter index, assets and canonical terminology data."""
import json
from pathlib import Path
import subprocess
import sys

from refresh_index import sheet_code

ROOT=Path(__file__).resolve().parents[1]
catalog=json.loads((ROOT/"catalog.json").read_text(encoding="utf-8"))
chapters=[chapter for part in catalog["parts"] for chapter in part["chapters"]]
assert [c["number"] for c in chapters]==list(range(1,64)),"Expected 63 ordered chapters"
seen=set()
for c in chapters:
    assert c["status"] in {"planned","draft","reviewed"}
    assert bool(c["pages"])==(c["status"]!="planned"),c["title"]
    for p in c["pages"]:
        file=(ROOT/p).resolve()
        assert file.is_relative_to(ROOT/"src") and p not in seen and file.is_file(),p
        seen.add(p)
    for t in c.get("terms",[]):
        assert t["term"].strip() and t["definition"].strip() and t["ref"].strip(),t
        assert t["ref"].startswith(f"{c['number']:02d}"),(c["title"],t)
codes=[sheet_code(p)[0] for c in chapters for p in c["pages"] if "/chapters/" in p]
assert len(codes)==len(set(codes)),"Sheet codes must be unique"
for c in chapters:
    for p in c["pages"]:
        assert "/chapters/" not in p or sheet_code(p)[0].startswith(f"{c['number']:02d}"),p
authored={f.relative_to(ROOT).as_posix() for f in (ROOT/"src/chapters").rglob("*.typ")}
assert authored<=seen,f"Pages missing in the catalog: {sorted(authored-seen)}"
assert (ROOT/"book.typ").is_file() and (ROOT/"src/frontmatter.typ").exists()
subprocess.run([sys.executable,str(ROOT/"scripts/refresh_index.py"),"--check"],check=True)
print(f"{len(chapters)} chapters; {sum(c['status']!='planned' for c in chapters)} authored chapter areas; {1+sum(c['page_count'] for c in chapters)} expected A4 pages")

"""Check chapter numbering, publication references, and declared coverage."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / "catalog.json").read_text())
chapters = [chapter for part in catalog["parts"] for chapter in part["chapters"]]
assert [c["number"] for c in chapters] == list(range(1, 46)), "Expected 45 ordered chapters"
book = (ROOT / "book.typ").read_text()
seen = set()
for c in chapters:
    assert c["status"] in {"planned", "draft", "reviewed"}
    assert bool(c["pages"]) == (c["status"] != "planned"), c["title"]
    for p in c["pages"]:
        assert p not in seen and (ROOT / p).is_file() and ('"' + p + '"') in book, p
        seen.add(p)
assert all((ROOT / p).exists() for p in ["src/frontmatter.typ", "src/style/page.typ", "release/reference.pdf"])
includes = {line.split('"')[1] for line in book.splitlines() if line.startswith("#include ")}
assert includes == seen | {"src/frontmatter.typ"}, f"Unexpected book/catalog difference: {includes ^ seen}"
print(f"{len(chapters)} chapters; {sum(c['status'] != 'planned' for c in chapters)} authored chapter areas; {len(seen)} authored pages")

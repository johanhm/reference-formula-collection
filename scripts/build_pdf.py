"""Compile the reference with the pinned Typst compiler (no plot regeneration)."""
import argparse
from pathlib import Path
import typst

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=root / "build" / "reference.pdf")
args = parser.parse_args()
args.output = args.output.resolve()
args.output.parent.mkdir(parents=True, exist_ok=True)
typst.compile(str(root / "book.typ"), output=str(args.output), root=str(root))
with args.output.open("rb") as pdf:
    if pdf.read(5) != b"%PDF-":
        raise RuntimeError("Typst output is not a PDF")
print(f"Built {args.output.name} ({args.output.stat().st_size:,} bytes)")

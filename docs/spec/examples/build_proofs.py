"""Build the A4 design samples offline without touching the published book."""

from pathlib import Path

import typst

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROOFS = (
    ("Page-design", "page-design", ""),
    ("Preview", "collections", "preview"),
    ("Library-plan", "library-plan", ""),
    ("Reference", "collections", "reference"),
    ("attachments/Countries", "collections", "countries"),
    ("attachments/Currencies", "currencies", ""),
    ("attachments/Learning-paths", "prerequisites", ""),
    ("Collections", "collections", "paired"),
    ("Subjects", "subject", ""),
)


def main() -> None:
    for name, source, mode in PROOFS:
        pdf, warnings = typst.compile_with_warnings(
            str(HERE / f"{source}.typ"),
            root=str(ROOT),
            sys_inputs={"proof": mode} if mode else {},
            ignore_system_fonts=True,
            timestamp=1798761600,
        )
        if warnings:
            raise RuntimeError(f"{name} produced Typst warnings: {warnings}")
        output = HERE / "compiled" / f"{name}.pdf"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(pdf)
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()

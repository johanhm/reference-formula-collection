"""Check the spec: links, course codes, field numbers and the coverage table.

Run it after every change in docs/spec:

    uv run docs/spec/check_spec.py

Add --table to print the coverage table for README.md.
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SPEC = Path(__file__).resolve().parent
CURRICULUM = SPEC / "curriculum"
SOURCES = ("university", "trade", "work", "life", "reference")
SHEETS_PER_COURSE = {"A": 5, "B": 3, "C": 2}

HEADING = re.compile(r"^#+ (.+)$", re.MULTILINE)
LINK = re.compile(r"\]\(([^)\s]+)\)")
DISCIPLINE = re.compile(r"^## ([A-Z]{3}) ", re.MULTILINE)
COURSE = re.compile(
    r"^- `([A-Z]{3}\d\d)` \*\*.+?\*\*(?: \(new\))?: (.+)$", re.MULTILINE
)
CODE_IN_TEXT = re.compile(r"`([A-Z]{3})(\d\d)?[A-Z]?(?:-\d\d)?`")


@dataclass
class CurriculumFile:
    """One file with disciplines, and the numbers shown in the coverage table."""

    path: Path
    title: str
    disciplines: dict[str, str]
    courses: list[str]
    sheets: int

    @property
    def source(self) -> str:
        """Folder name: university, trade, work, life or reference."""
        return self.path.parent.name

    def row(self) -> str:
        """Return this file's row in the coverage table."""
        link = self.path.relative_to(SPEC).as_posix()
        counts = f"{len(self.disciplines)} | {len(self.courses):,} | {self.sheets:,}"
        return f"| [{self.title}]({link}) | {counts} |"


def read_curriculum_file(path: Path) -> CurriculumFile:
    """Split a curriculum file into disciplines and estimate its sheets."""
    text = path.read_text(encoding="utf-8")
    starts = [*DISCIPLINE.finditer(text)]
    ends = [*(start.start() for start in starts[1:]), len(text)]
    disciplines = {
        start[1]: text[start.start() : end]
        for start, end in zip(starts, ends, strict=True)
    }
    sheets = 0
    for section in disciplines.values():
        depth = re.search(r"^Depth ([ABC])\.", section, re.MULTILINE)
        written = [
            topics
            for _, topics in COURSE.findall(section)
            if not topics.startswith("see ")
        ]
        sheets += len(written) * (SHEETS_PER_COURSE[depth[1]] if depth else 0)
    title = text.partition("\n")[0].removeprefix("# ")
    codes = [code for code, _ in COURSE.findall(text)]
    return CurriculumFile(path, title, disciplines, codes, sheets)


def coverage_rows(files: list[CurriculumFile]) -> list[str]:
    """Return the rows of the coverage table, with a total for each source."""
    rows: list[str] = []
    for source in SOURCES:
        group = [file for file in files if file.source == source]
        rows.append(
            total_row(source.capitalize().replace("Trade", "Trade school"), group)
        )
        rows.extend(file.row() for file in group)
    return [*rows, total_row("Total", files)]


def total_row(name: str, files: list[CurriculumFile]) -> str:
    """Return a bold row that adds up several files."""
    disciplines = sum(len(file.disciplines) for file in files)
    courses = sum(len(file.courses) for file in files)
    sheets = sum(file.sheets for file in files)
    return f"| **{name}** | **{disciplines}** | **{courses:,}** | **{sheets:,}** |"


def anchors(text: str) -> set[str]:
    """Return the link targets that GitHub makes from the headings."""
    return {
        re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        for heading in HEADING.findall(text)
    }


def check_links(page: Path) -> list[str]:
    """Return links to files or headings that do not exist."""
    problems: list[str] = []
    for link in LINK.findall(page.read_text(encoding="utf-8")):
        if "://" in link:
            continue
        target, _, heading = link.partition("#")
        file = (page.parent / target).resolve() if target else page
        if not file.exists():
            problems.append(f"{page.name}: no file for {link}")
        elif heading and heading not in anchors(file.read_text(encoding="utf-8")):
            problems.append(f"{page.name}: no heading for {link}")
    return problems


def check_codes(page: Path, disciplines: set[str], courses: set[str]) -> list[str]:
    """Return codes in the text that are not in the curriculum."""
    return [
        f"{page.name}: unknown code {discipline}{number}"
        for discipline, number in CODE_IN_TEXT.findall(page.read_text(encoding="utf-8"))
        if discipline not in disciplines
        or (number and discipline + number not in courses)
    ]


def check_fields(files: list[CurriculumFile], courses: set[str]) -> list[str]:
    """Check that every discipline has a valid field and is in the right file."""
    data = json.loads((SPEC / "fields.json").read_text(encoding="utf-8"))
    names: dict[str, str] = data["fields"]
    homes: dict[str, dict[str, str]] = data["disciplines"]
    problems = [
        f"fields.json: unknown course or field {course} {field}"
        for course, field in data["courses"].items()
        if course not in courses or field not in names
    ]
    found = {
        code
        for file in files
        if file.source != "reference"
        for code in file.disciplines
    }
    problems += [f"fields.json: {code} has no match" for code in found ^ homes.keys()]
    for file in files:
        for code, section in file.disciplines.items():
            field = homes.get(code, {}).get("field", "")
            if not field:
                continue
            if f"UNESCO field {field} {names.get(field)}." not in section:
                problems.append(
                    f"{file.path.name}: field line of {code} should say {field}"
                )
            in_numbered_file = (
                file.source == "university" and code not in data["foundations"]
            )
            if in_numbered_file and file.path.name[:2] != field[:2]:
                problems.append(f"{file.path.name}: {code} belongs in {field[:2]}")
    return problems


def find_problems(files: list[CurriculumFile]) -> list[str]:
    """Run every check and return the problems in plain words."""
    codes = [code for file in files for code in file.courses]
    disciplines = {code for file in files for code in file.disciplines}
    problems = [
        f"curriculum: {code} is used twice"
        for code in set(codes)
        if codes.count(code) > 1
    ]
    for page in sorted(SPEC.rglob("*.md")):
        problems += check_links(page)
        problems += check_codes(page, disciplines, set(codes))
    problems += check_fields(files, set(codes))
    readme = (SPEC / "README.md").read_text(encoding="utf-8")
    problems += [
        f"README.md: table needs {row}"
        for row in coverage_rows(files)
        if row not in readme
    ]
    return problems


def main() -> None:
    """Print the coverage table, or the problems found."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true", help="print the coverage table")
    arguments = parser.parse_args()
    files = [read_curriculum_file(path) for path in sorted(CURRICULUM.glob("*/*.md"))]
    if arguments.table:
        print("\n".join(coverage_rows(files)))
        return
    problems = find_problems(files)
    print("\n".join(problems) or f"Spec is fine: {total_row('total', files)}")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()

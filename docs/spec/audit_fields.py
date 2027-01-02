"""Recalculate the field audit from the proposal. No production catalog changes."""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

SPEC = Path(__file__).resolve().parent
COURSE = re.compile(r"- `([A-Z]{3}\d{2})` \*\*(.+?)\*\*(?: \(new\))?: (.*)")


def audit(export: bool) -> None:
    data = json.loads((SPEC / "isced.json").read_text())
    groups: dict[str, list[str]] = data["discipline_candidates"]
    courses: dict[str, list[str]] = data["course_candidates"]
    fields = (SPEC / "field-map.md").read_text()
    named = set(re.findall(r"^\| (\d{4}) ", fields, re.MULTILINE))
    # 0719 includes nanotechnology. It is outside the named-field tally.
    for key, values in (groups | courses).items():
        if len(set(values)) != len(values) or set(values) - named - {"0719"}:
            raise ValueError(f"Unknown or repeated field for {key}")

    writer = csv.writer(sys.stdout)
    if export:
        writer.writerow(
            [
                "Source",
                "Local group",
                "Course",
                "Title",
                "Basis",
                "Broad candidates",
                "Narrow candidates",
                "Detailed candidates",
            ]
        )
    seen: set[str] = set()
    totals: Counter[tuple[str, int, int]] = Counter()
    for path in sorted((SPEC / "curriculum").glob("*/*.md")):
        source = path.parent.name
        if source == "reference":
            continue
        for line in path.read_text().splitlines():
            if not line.startswith("- "):
                continue
            entry = COURSE.fullmatch(line)
            if not entry:
                raise ValueError(f"Unexpected course entry in {path.name}: {line}")
            code, title, topics = entry.groups()
            if topics.startswith("see "):
                continue
            if code in seen:
                raise ValueError(f"Duplicate course {code}")
            seen.add(code)
            candidates = courses.get(code, groups[code[:3]])
            row = [
                source,
                path.stem[:2],
                code,
                title,
                "course" if code in courses else "discipline",
            ]
            for digits in (2, 3, 4):
                codes = sorted({field[:digits] for field in candidates})
                row.append(" ".join(codes))
                group = "University" if source == "university" else "Other"
                for subset in (group, "All"):
                    totals[subset, digits, min(2, len(codes))] += 1
            if export:
                writer.writerow(row)

    stale = (groups.keys() - {code[:3] for code in seen}) | (courses.keys() - seen)
    if stale:
        raise ValueError(f"Unused candidates for {sorted(stale)}")
    if not export:
        print("Source       Digits     Single   Multiple       Open      Total")
        for group in ("University", "Other", "All"):
            for digits in (2, 3, 4):
                counts = [totals[group, digits, i] for i in (1, 2, 0)]
                values = "".join(f"{n:11,}" for n in [*counts, sum(counts)])
                print(f"{group:12}{digits:6}{values}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="list every content course")
    audit(parser.parse_args().csv)

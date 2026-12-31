"""Validate calendar versions and their matching dated changelog entry."""
import re
from datetime import date


def validate_calver(value: str) -> tuple[int, int, int]:
    match = re.fullmatch(r"([0-9]{4})\.([0-9]{2})\.(0|[1-9][0-9]*)", value)
    if not match:
        raise ValueError("VERSION must be YYYY.ww.patch with a two-digit ISO week")
    year, week, patch = map(int, match.groups())
    date.fromisocalendar(year, week, 1)
    return year, week, patch

def release_notes(value: str, changelog: str) -> str:
    year, week, _ = validate_calver(value)
    heading = re.compile(r"^## \[" + re.escape(value) + r"\] - ([0-9]{4}-[0-9]{2}-[0-9]{2})$", re.MULTILINE)
    matches = list(heading.finditer(changelog))
    if len(matches) != 1:
        raise ValueError(f"CHANGELOG.md must have exactly one dated entry for {value}")
    match = matches[0]
    stamp = date.fromisoformat(match.group(1))
    if tuple(stamp.isocalendar()[:2]) != (year, week):
        raise ValueError("Changelog date must fall in the version's ISO week-year and week")
    next_heading = re.search(r"^## \[", changelog[match.end():], re.MULTILINE)
    end = match.end() + next_heading.start() if next_heading else len(changelog)
    return changelog[match.start():end].strip()

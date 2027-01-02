"""Draw the figures of the book.

draw.py                            everything
draw.py functions                  all pictures of one folder
draw.py functions/linear-function  one picture; the short name linear-function also works
draw.py generate_30_electronics    an old script
draw.py --changed                  what is affected by files changed since the last commit
draw.py --list                     names and descriptions; draws nothing
"""

import argparse
import os
import subprocess
import sys
import time
import traceback
from collections.abc import Callable, Iterable
from concurrent.futures import ProcessPoolExecutor, as_completed
from difflib import get_close_matches
from pathlib import Path, PurePosixPath

from drawing.registry import PICTURE_FOLDER, Picture, load_pictures
from old_figure_scripts import old_scripts, run_old_script, scripts_using

ROOT = Path(__file__).resolve().parents[1]


def draw_picture(name: str) -> None:
    load_pictures()[name].save()


def seconds_for(draw: Callable[[str], None], name: str) -> float:
    start = time.perf_counter()
    draw(name)
    return time.perf_counter() - start


def draw_all(pictures: Iterable[str], scripts: Iterable[str]) -> bool:
    """Draw in parallel and say whether all worked. One broken figure does not stop the others."""
    worked = True
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        jobs = {pool.submit(seconds_for, run_old_script, name): name for name in scripts}
        jobs |= {pool.submit(seconds_for, draw_picture, name): name for name in pictures}
        for job in as_completed(jobs):
            if error := job.exception():
                worked = False
                print(f"FAILED {jobs[job]}", flush=True)
                traceback.print_exception(error)
            else:
                print(f"ok     {jobs[job]}  {job.result():.1f} s", flush=True)
    return worked


def find(wanted: str, pictures: dict[str, Picture]) -> tuple[set[str], set[str]]:
    """Pictures and old scripts that belong to a name given on the command line."""
    found = {
        name
        for name in pictures
        if wanted in (name, PurePosixPath(name).name) or name.startswith(f"{wanted}/")
    }
    scripts = {wanted} & set(old_scripts())
    if not found and not scripts:
        known = [*pictures, *(PurePosixPath(name).name for name in pictures), *old_scripts()]
        similar = get_close_matches(wanted, known)
        hint = f" Did you mean {', '.join(similar)}?" if similar else " Try --list."
        sys.exit(f"There is no picture, folder or old script called {wanted!r}.{hint}")
    return found, scripts


def find_changed(pictures: dict[str, Picture]) -> tuple[set[str], set[str]]:
    """Pictures and old scripts affected by files that differ from the last commit."""
    changed: set[PurePosixPath] = set()
    for command in (
        ("git", "diff", "--name-only", "--relative", "HEAD", "--", "."),
        ("git", "ls-files", "--others", "--exclude-standard", "--", "."),
    ):
        done = subprocess.run(
            command, cwd=ROOT / "scripts", capture_output=True, text=True, check=True
        )
        changed |= {PurePosixPath(line) for line in done.stdout.splitlines()}
    kit_changed = any(file.parts[0] == "drawing" for file in changed)
    sheets = {".".join(file.with_suffix("").parts) for file in changed}
    found = {name for name, picture in pictures.items() if kit_changed or picture.sheet in sheets}
    return found, scripts_using(file.stem for file in changed if len(file.parts) == 1)


def leftover_files(pictures: dict[str, Picture]) -> list[Path]:
    """SVG files that no function draws any more, for example after a new name."""
    known = {picture.file for picture in pictures.values()}
    return sorted(set(PICTURE_FOLDER.rglob("*.svg")) - known)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("names", nargs="*", help="pictures, folders or old scripts")
    parser.add_argument("--changed", action="store_true", help="draw only what has changed")
    parser.add_argument("--list", action="store_true", help="print the names and draw nothing")
    args = parser.parse_args()
    if args.changed and args.names:
        parser.error("give names or --changed, not both")

    pictures = load_pictures()
    selected, scripts = set(pictures), set(old_scripts())
    if args.changed:
        selected, scripts = find_changed(pictures)
    elif args.names:
        matches = [find(name, pictures) for name in args.names]
        selected = set[str]().union(*(found for found, _ in matches))
        scripts = set[str]().union(*(found for _, found in matches))

    if args.list:
        for name in sorted(selected):
            print(f"{name}\n    {pictures[name].description}")
        for name in sorted(scripts):
            print(f"{name}  (old script)")
        return 0

    worked = draw_all(sorted(selected), sorted(scripts))
    print(f"{len(selected)} pictures and {len(scripts)} old scripts")
    leftovers = leftover_files(pictures)
    for file in leftovers:
        print(f"No function draws {file.relative_to(ROOT).as_posix()}. Delete it or fix the name.")
    return 0 if worked and not leftovers else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Run the generate_NN_*.py scripts of the chapters that are not in figures/ yet.

Delete this file together with the last of those scripts, figkit.py, circuitkit.py and
symbolkit.py.
"""

import os
import re
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def old_scripts() -> dict[str, Path]:
    """All old scripts by name, for example "generate_30_electronics"."""
    return {file.stem: file for file in sorted(SCRIPTS.glob("generate_*.py"))}


def scripts_using(changed_modules: Iterable[str]) -> set[str]:
    """Old scripts that are changed themselves or import a changed module, also indirectly."""
    affected = set(changed_modules)
    imports = {
        name: set(
            re.findall(r"^(?:from|import) (\w+)", file.read_text(encoding="utf-8"), re.MULTILINE)
        )
        for name, file in old_scripts().items()
    }
    imports |= {"circuitkit": {"figkit"}, "symbolkit": {"figkit"}}
    while new := {name for name, used in imports.items() if used & affected} - affected:
        affected |= new
    return affected & set(old_scripts())


def run_old_script(name: str) -> None:
    done = subprocess.run(
        [sys.executable, str(old_scripts()[name])],
        cwd=SCRIPTS.parent,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"},
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr)

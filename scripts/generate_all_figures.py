"""Regenerate all vector figures; authored Typst and the catalog are untouched."""

from __future__ import annotations

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parents[1]
env = {**os.environ, "FORMULA_WRITE_SOURCES": "0", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}


def run(script: Path) -> str | None:
    """Each generator is independent and writes only its own figures."""
    start = time.perf_counter()
    done = subprocess.run([sys.executable, str(script)], cwd=root, env=env, capture_output=True, text=True, check=False, encoding="utf-8")
    print(("ok     " if done.returncode == 0 else "FAILED ") + f"{script.name}  {time.perf_counter() - start:.1f} s", flush=True)
    return None if done.returncode == 0 else f"{script.name}\n{done.stderr}"


scripts = [s for s in sorted((root / "scripts").glob("generate_*.py")) if s.name != Path(__file__).name]
with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
    failed = [error for error in pool.map(run, scripts) if error]
if failed:
    sys.exit("\n".join(failed))

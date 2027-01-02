"""Run the repository source checks."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

import typst

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools/lint"
NODE_BIN = TOOLS / "node_modules/.bin"
FORMATTED = ("scripts/draw.py", "scripts/old_figure_scripts.py", "scripts/drawing", "scripts/figures")


def lint_python() -> bool:
    checks = [
        run_check("Ruff", sys.executable, "-m", "ruff", "check", "."),
        run_check("Ruff format", sys.executable, "-m", "ruff", "format", "--check", *FORMATTED),
        run_check("Pyright strict", NODE_BIN / "pyright", "--pythonpath", sys.executable),
    ]
    return all(checks)


def source_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    paths = (Path(os.fsdecode(name)) for name in result.stdout.split(b"\0") if name)
    return sorted(path for path in paths if (ROOT / path).is_file())


def unique_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def invalid_json_constant(value: str) -> object:
    raise ValueError(f"{value} is outside the JSON number grammar")


def lint_data(files: list[Path]) -> bool:
    print("JSON, TOML and SVG", flush=True)
    passed = True
    for file in files:
        path = ROOT / file
        try:
            if file.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys, parse_constant=invalid_json_constant)
            elif file.suffix == ".toml":
                tomllib.loads(path.read_text(encoding="utf-8"))
            elif file.suffix == ".svg" and ET.parse(path).getroot().tag != "{http://www.w3.org/2000/svg}svg":
                raise ValueError("expected an SVG document root")
        except (ValueError, ET.ParseError) as error:
            print(f"{file}: {error}")
            passed = False
    return passed


def run_check(name: str, *command: str | Path) -> bool:
    print(name, flush=True)
    return subprocess.run(command, cwd=ROOT, check=False).returncode == 0


def lint_other_sources() -> bool:
    files = source_files()
    yaml = [file for file in files if file.suffix in {".yaml", ".yml", ".cff"}]
    markdown = [file for file in files if file.suffix in {".md", ".markdown"}]
    shell = [file for file in files if file.suffix in {".sh", ".bash"}]
    projects = [file for file in files if file.suffix == ".gpr"]
    executables = ("actionlint", "shellcheck", "gprbuild") if projects else ("actionlint", "shellcheck")
    for executable in executables:
        if shutil.which(executable) is None:
            raise FileNotFoundError(f"{executable} is required. See the lint setup in README.md.")

    checks = [
        run_check("YAML and citation metadata", sys.executable, "-m", "yamllint", "--strict", *yaml),
        run_check("Markdown", NODE_BIN / "markdownlint-cli2", *markdown),
        run_check("GitHub Actions and embedded shell scripts", "actionlint"),
        lint_data(files),
    ]
    if shell:
        checks.append(run_check("Shell scripts", "shellcheck", *shell))
    for project in projects:
        (ROOT / "build").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="lint-ada-", dir=ROOT / "build") as directory:
            checks.append(run_check(
                f"Ada and GPR ({project})",
                "gprbuild", "-q", "-c", "-U", "-P", project,
                f"--relocate-build-tree={directory}", "-cargs:Ada", "-gnaty", "-gnatwa", "-gnatwe",
            ))
    print("Typst compiler diagnostics", flush=True)
    _, warnings = typst.compile_with_warnings(str(ROOT / "book.typ"), root=str(ROOT), ignore_system_fonts=True)
    for warning in warnings:
        print(warning)
    return all(checks) and not warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python-only", action="store_true", help="Run Ruff and Pyright only.")
    args = parser.parse_args()
    try:
        python_ok = lint_python()
        if args.python_only:
            return 0 if python_ok else 1
        sources_ok = lint_other_sources()
    except (OSError, subprocess.CalledProcessError, ValueError, typst.TypstError) as error:
        print(f"Lint could not complete: {error}", file=sys.stderr)
        return 1
    return 0 if python_ok and sources_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

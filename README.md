# Reference Formula Collection

A compact, print-first reference for mathematics, physics, chemistry, mechanical and electrical engineering, computing, economics and the working life of an engineer. A4, classical serif type, black and white: every card holds a formula or rule, its conditions and a plot or drawing.

**[Download the latest published PDF](../../releases/latest/download/reference.pdf)** · [All releases](../../releases) · [CI builds](../../actions/workflows/build-pdf.yml)

The [chapter catalog](catalog.json) tracks all 63 chapters in 11 parts, with source pages, glossary terms, references and PDF page ranges. This is a practical first-pass engineering reference, intended to be expanded and independently reviewed.

Every sheet has a code such as **33C**, printed at the top right, and every card a number such as **33C-02**. Cross-references in the text use these codes. The alphabetical index at the end links more than 1,500 terms to their printed pages.

## Build
Install Typst CLI 0.15.1 or the pinned typst-py 0.15.2 compiler binding (which embeds Typst 0.15.1). The vector figures are checked in, so no additional Python packages are needed for an ordinary PDF compile.

```sh
mkdir -p build
typst compile --ignore-system-fonts book.typ build/reference.pdf
```

For reproducible plot generation (optional):
```sh
python -m pip install -r requirements-plots.txt
python scripts/generate_all_figures.py
```

```sh
python scripts/refresh_index.py
python scripts/check_catalog.py
```

## Lint locally

Use Python 3.12, Node.js 24, GNAT, GPRbuild, ShellCheck and actionlint. On Ubuntu or WSL, install the Ada and shell tools with `sudo apt-get install gnat gprbuild shellcheck`. Put the actionlint 1.7.12 binary on your PATH. [actionlint release](https://github.com/rhysd/actionlint/releases/tag/v1.7.12)

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements-build-linux-x64.txt
python -m pip install -r requirements-lint.txt
npm ci --prefix tools/lint --ignore-scripts --no-audit --no-fund
python scripts/lint.py
```

The lint workflow runs the same command. Ruff and Pyright strict check Python. Markdown and YAML have dedicated linters. Actionlint and ShellCheck check GitHub Actions and shell scripts. GPRbuild validates Ada projects and runs GNAT style checks with warnings treated as errors. The suite also checks Typst compiler warnings, JSON and TOML syntax, duplicate JSON keys, and SVG document syntax. [Ruff](https://docs.astral.sh/ruff/linter/) · [Pyright configuration](https://github.com/microsoft/pyright/blob/main/docs/configuration.md)

Run `python scripts/lint.py --python-only` to run Ruff and Pyright strict across the Python tree. Both checks require a clean result.

## Continuous integration

The [Build reference PDF](../../actions/workflows/build-pdf.yml) GitHub Actions workflow runs on pushes and pull requests to `master`, and can be dispatched manually. It verifies the chapter catalog and compiles the book with Typst 0.15.1 via the pinned 0.15.2 Python binding; the resulting PDF is available in the run's **Artifacts** as `reference-pdf`. CI packages the compiled PDF, CHANGELOG, versioned release notes, SHA-256 checksums, build metadata, build-dependency CycloneDX SBOM, and license/third-party notices. Artifacts expire after 90 days. A separate publishing job runs only for successful pushes to `master` or manual runs on `master`: it creates a permanent GitHub Release and matching tag for an unpublished version, with the PDF and a complete integrity/notice bundle. It never replaces an existing release. Pull requests and tag builds only build and validate. No website is deployed.

## Release and integrity

The version in `VERSION` uses **CalVer `YYYY.ww.patch`**: ISO week-numbering year, two-digit ISO week (`01`–`53` when valid), and non-negative patch counter, starting at `0` each week. For example, `2026.53.0`, `2026.53.1`, `2027.01.0`. The year is the ISO week-year, which can differ from the calendar year near New Year.

To publish a new edition, update `VERSION`, `CITATION.cff`, and the matching dated section in [CHANGELOG.md](CHANGELOG.md). The changelog date must fall in the version's ISO week. Once a version has been published, increment the patch for another edition in the same week; never reuse an existing release version. Review all altered pages before merging. CI publishes `vYYYY.ww.patch` on successful `master` builds for unpublished versions. A tag mismatch fails the packaging job. Download the standalone PDF or the full release bundle; `RELEASE_SHA256SUMS` verifies the two, and the bundle's `SHA256SUMS` verifies every packaged file.

For a reproducible Linux x86-64 build:

```sh
python -m pip install --require-hashes -r requirements-build-linux-x64.txt
export SOURCE_DATE_EPOCH=$(git log -1 --format=%ct)
python scripts/check_catalog.py
python scripts/build_pdf.py
python scripts/package_artifact.py
(cd build/artifact && sha256sum -c SHA256SUMS)
```

The CI build uses bundled compiler fonts only and the checked-in monochrome SVGs; no plot regeneration or system-font discovery. See [Third-party notices](THIRD_PARTY_NOTICE.md) and the [content references](REFERENCES.md). The SBOM describes the direct pinned build/toolchain dependencies (not a complete SBOM of the underlying hosted operating system).

## Layout

```text
book.typ                   # Entry point, only authored pages
catalog.json               # Ordered scope and coverage status
src/
  style/page.typ            # Shared Typst print design
  frontmatter.typ           # Compact contents and coverage
  chapters/NN-slug/         # Authored sheets, numbered in reading order
  appendices/terminology.typ # Alphabetical glossary; grows with chapters
assets/chapters/NN/         # Reproducible vector figures, one per card (33C-02.svg)
REFERENCES.md              # Chapter-specific sources
scripts/
  figkit.py                 # Small drawing kit: axes, curves, arrows, boxes, labels
  symbolkit.py              # Grid of drawing symbols for chapter 61
  generate_NN_*.py          # Figures of chapter NN; writes figures only
  generate_all_figures.py   # Runs all generators in parallel
  refresh_index.py          # Page ranges and alphabetical index
  check_catalog.py          # Validates chapters, sheet codes and index
build/reference.pdf         # Local build output (ignored; CI provides PDF artifact)
AGENTS.md                   # Editorial and engineering rules for contributors
```

## Editorial principles

One concept, one canonical definition, one lookup location. Every formula has its conditions and a visual example when meaningful. Distinguish axioms, definitions, theorems, empirical laws and approximations. All indexed terminology links to the relevant printed page(s), with a single page-number convention. Use SI units and print-safe monochrome plots with scales, dimensions and captions.

The former website and original starter PDF remain recoverable through Git history; GitHub Pages is disabled. The repository tracks only sources and vector assets. No generated PDF is committed; CI publishes build artifacts and permanent versioned GitHub Releases.

## License

Original reference content: CC BY 4.0. Original scripts and build code: MIT. See [LICENSE.md](LICENSE.md) and [THIRD_PARTY_NOTICE.md](THIRD_PARTY_NOTICE.md).

# Reference Formula Collection

A compact, print-first reference for university mathematics, physics, mechanical engineering, electrical engineering and computing. A4, classical serif type, black and white, concise formulas with their conditions, and useful plots or engineering diagrams.

**[Download the latest PDF build from GitHub Actions](../../actions/workflows/build-pdf.yml)** (open the latest successful run, then download the `reference-pdf` artifact).

The [chapter catalog](catalog.json) tracks all 45 implemented chapter areas, source pages, glossary terms, references, and PDF page ranges. This is a practical first-pass university engineering reference, intended to be expanded and independently reviewed.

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

## Continuous integration

The [Build reference PDF](../../actions/workflows/build-pdf.yml) GitHub Actions workflow runs on pushes and pull requests to `master`, and can be dispatched manually. It verifies the chapter catalog and compiles the book with Typst 0.15.1 via the pinned 0.15.2 Python binding; the resulting PDF is available in the run's **Artifacts** as `reference-pdf`. CI packages the compiled PDF, CHANGELOG, versioned release notes, SHA-256 checksums, build metadata, build-dependency CycloneDX SBOM, and license/third-party notices. It does not deploy a website or write to the repository. Artifacts expire after 90 days; a maintainer may manually publish a version-matching tagged artifact as a persistent GitHub Release.

## Release and integrity

The version in `VERSION` is the content release version. Maintain the [changelog](CHANGELOG.md) and review all altered pages. A `vX.Y.Z` tag builds the matching version; a tag mismatch fails the packaging job.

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
  chapters/                 # Numeric, dependency-ordered subject folders
  appendices/terminology.typ # Alphabetical glossary; grows with chapters
assets/                     # Reproducible vector plots and engineering diagrams
REFERENCES.md              # Chapter-specific sources
scripts/                    # Figure generation and catalog validation
build/reference.pdf         # Local build output (ignored; CI provides PDF artifact)
AGENTS.md                   # Editorial and engineering rules for contributors
```

## Editorial principles

One concept, one canonical definition, one lookup location. Every formula has its conditions and a visual example when meaningful. Distinguish axioms, definitions, theorems, empirical laws and approximations. All terminology is indexed. Use SI units and print-safe monochrome plots with scales, dimensions and captions.

The former website and original starter PDF remain recoverable through Git history; GitHub Pages is disabled. The repository tracks only sources and vector assets. No generated PDF is committed; CI publishes the PDF build artifact.

## License

Original reference content: CC BY 4.0. Original scripts and build code: MIT. See [LICENSE.md](LICENSE.md) and [THIRD_PARTY_NOTICE.md](THIRD_PARTY_NOTICE.md).

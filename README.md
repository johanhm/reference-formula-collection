# Reference Formula Collection

A compact, print-first reference for university mathematics, physics, mechanical engineering, electrical engineering and computing. A4, classical serif type, black and white, concise formulas with their conditions, and useful plots or engineering diagrams.

**[Download the current reference PDF](release/reference.pdf)**

This is the foundation of an expanding reference book, not a finished encyclopedia. The live book contains a small, deliberately authored starter set; the [chapter catalog](catalog.json) states the full 45-chapter roadmap and distinguishes planned from draft content.

## Build
Install Typst 0.15.2 or a compatible version. The vector figures are checked in, so no additional Python packages are needed for an ordinary PDF compile.

```sh
mkdir -p build
typst compile book.typ build/reference.pdf
```

For reproducible plot generation (optional):
```sh
python -m pip install -r requirements-plots.txt
python scripts/generate_function_plots.py
python scripts/generate_statics_diagrams.py
```

```sh
python scripts/check_catalog.py
```

## Continuous integration

The [Build reference PDF](../../actions/workflows/build-pdf.yml) GitHub Actions workflow runs on pushes and pull requests to `master`, and can be dispatched manually. It verifies the chapter catalog and compiles the book with Typst 0.15.2; the resulting PDF is available in the run's **Artifacts** as `reference-pdf`. CI does not deploy a website or write to the repository.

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
scripts/                    # Figure generation and catalog validation
release/reference.pdf       # Compiled printable reference
AGENTS.md                   # Editorial and engineering rules for contributors
```

## Editorial principles

One concept, one canonical definition, one lookup location. Every formula has its conditions and a visual example when meaningful. Distinguish axioms, definitions, theorems, empirical laws and approximations. All terminology is indexed. Use SI units and print-safe monochrome plots with scales, dimensions and captions.

The former website remains recoverable through the Git history; its legacy Sphinx/HTML files are no longer part of the current reference.

# Reference Formula Collection — contributor instructions

## Purpose
Build an evergreen, compact, A4 black-and-white engineering reference book, covering university mathematics, physics, and engineering. It is a lookup resource, never a verbose textbook. The approved chapter plan is `catalog.json`; `book.typ` includes the authored pages in dependency order. Do not mark planned material as complete or add empty pages to the book.

## Canonical structure
- `src/style/page.typ` is the shared print design; preserve the approved serif typography, narrow A4 margins, restrained rules and compact formula cards.
- `src/chapters/NN-slug/` contains authored Typst pages organized by chapter number. `assets/plots/` and `assets/diagrams/` hold vector visuals.
- Use one canonical definition and formula identifier per concept; link cross-references to it rather than duplicating inconsistent definitions. Keep `src/appendices/terminology.typ` and the chapter catalog current; the alphabetical terminology/symbol/formula index grows as content is written.
- Mark each chapter as planned, draft or reviewed. A draft can be useful but must never claim complete coverage.
- Use English consistently. Preserve standard scientific symbols, SI units, conventional notation and labeled variables. Explain all technical terminology precisely, including differences between easily confused terms. Use units/dimensions wherever applicable.
- Distinguish axioms (assumed mathematical premises), definitions (meaning), theorems (proved results), empirical laws (physical findings), models and their conditions. Explicitly state domains, assumptions, sign conventions, limiting cases and valid regimes. A formula is not complete without those where relevant.
- Each mathematical relationship should have a meaningful plot when possible; each physical or engineering relationship must have a plot, correctly labeled schematic, geometric sketch, cross-section, circuit, phase diagram or free-body diagram wherever it adds understanding. Select dimensionality to suit the idea (1D/2D/3D), not decoration. Label axes, units, essential dimensions, vectors, arrows, legends and example parameters. Use line type, hatching and symbols, not color, to encode distinctions. Prefer reproducible vector graphics, not AI-generated scientific diagrams.
- Keep source and generated SVGs in Git. Plot generators must reproduce the examples in the equations. Avoid placeholder illustrations and misleading axes. Do not exaggerate numerical precision.
- Use Typst for the book, not HTML or GitHub Pages. Do not introduce web publication, external services or proprietary templates. A small dependency on Python/Matplotlib is permitted for reproducible plots; the checked-in SVGs mean a normal build needs only Typst.
- Verify each changed page at print size by compiling and rendering it, then inspect for overflow, clipping, incorrect notation, alignment and page count. Run `python scripts/check_catalog.py`. Update `release/reference.pdf` from the exact authored sources. Do not push without the owner's direction.

# Changelog

Notable changes are recorded here. Versions use CalVer `YYYY.ww.patch` (ISO week-year, week and within-week patch counter). Each edition begins at patch 0 in a new week, and increments for subsequent editions in that week.

## [Unreleased]
### Added
- Eighteen new chapters (45 to 63 in total): particle physics and fundamental fields; black holes, cosmology and the observable universe; machine elements and manufacturing; robotics, embedded systems and vehicle networks; machine learning and AI with physics; economics; accounting and corporate finance; financial mathematics and investing; strategy and operations; communication, organization and project management; rhetoric and presenting; psychology, leadership and learning; negotiation, decisions, ethics and law; innovation and entrepreneurship; compliance; safety, explosion protection (ATEX) and dangerous goods; a library of drawing symbols; and a guide to standards and laws.
- Fractals; Kalman and other filters; robust and predictive control; probability, statistics and stochastic processes; atoms, bonds, periodic table and batteries; map of the nuclides and decay chains; general relativity.
- Software sheets: network layers and protocols, interfaces for mechanical engineers, architecture styles and design patterns, compilers and just-in-time compilation, tools, CI/CD, licenses, data centers, semantic and calendar versioning.
- Compliance sheets: self-declaration and type approval, electromagnetic compatibility, conformity of production and audits, cybersecurity and data protection, battery passport, part numbers and labels.
- Full official titles for more than 200 standards, regulations and directives.
- `scripts/figkit.py` and `scripts/symbolkit.py`, small drawing kits without external dependencies.

### Changed
- Rewrote the existing chapters as sheets of compact cards, each with formula, conditions and a drawing or plot. All figures were redrawn in one classic black-and-white style and in the typeface of the book.
- Constants, special functions and the index moved to chapters 59, 60 and 63. Every sheet has a unique code, and all cross-references use it.
- The index is more compact, prints subscripts correctly and places page numbers on the title line. Figure generators run in parallel.
- American spelling throughout; official titles keep their original spelling.

### Removed
- Superseded figure generators and figures; they remain in the Git history.

### Limitations
- All chapters are drafts without independent review. Values marked typical are for orientation. Pages on law, compliance, safety and investing are no professional advice; dates and limits must be checked against the current official text.

## [2026.53.2] - 2026-12-29
### Fixed
- Corrected the reported mathematical typesetting defects (including Shockley diode, series thermal resistance, LMTD, binomial, CDF derivative, chemical kinetics, logarithmic and trigonometric identities) and analogous subscript, quotient and product notation.
- Corrected von Mises yield-locus orientation, positive-sequence phasors, Stokes orientation and simply-supported beam deflection diagrams.
- Constrained display formulas to their column widths; reviewed the reported layout issues.
- Replaced ambiguous glossary identifiers with clickable references to the exact printed pages; added index-resolution regression tests.

### Added
- Original illustrated SI base-unit definitions, physical quantities, exact relations to defining constants, historical context and a non-circular dependency map.
- Expanded electronics and component engineering, including ideal and real circuit behavior, qualification and reliability, with sources and worked diagrams.

## [2026.53.1] - 2026-12-29
### Added
- Dedicated illustrated-by-worked-example symbol guides for logic, sets, arithmetic, calculus, linear algebra, statistics, transforms and Greek notation.
- Seven modern SI unit definitions and their historical context, the full SI prefix table with decimal factors and powers of ten, and all 22 named derived SI units expanded into base units.
- Linked glossary entries for the new notation and metrology concepts.

## [2026.53.0] - 2026-12-29
### Added
- Initial print-first engineering reference across the 45 approved chapter areas, from mathematics through mechanics, thermal and electrical engineering, modern physics, computing and reference appendices.
- A4 monochrome Typst layouts, reproducible figures, physical constants and conversion tables, and an alphabetical linked terminology index.
- GitHub Actions PDF validation, deterministic compiler settings, build metadata, SHA-256 checksums, and a scoped build-dependency SBOM.
- Contribution, security, source attribution and third-party notice files.
- Calendar versioning, permanent GitHub Releases, downloadable PDF and comprehensive release bundle.

### Changed
- Replaced the legacy Sphinx/HTML website with a modular Typst book and chapter catalog.
- The source repository no longer tracks a compiled PDF; CI artifacts are the build output.

### Removed
- GitHub Pages deployment and obsolete website files. Original Git history is preserved.

### Limitations
- Initial chapter coverage is a substantive draft, not an exhaustive or independently certified engineering reference. Assumptions and limitations are stated with the formula cards; confirm safety-critical calculations against authoritative standards and domain expertise.

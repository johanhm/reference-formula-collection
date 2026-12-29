# Changelog

Notable changes are recorded here. Versions use CalVer `YYYY.ww.patch` (ISO week-year, week and within-week patch counter). Each edition begins at patch 0 in a new week, and increments for subsequent editions in that week.

## [Unreleased]
- No changes recorded yet.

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

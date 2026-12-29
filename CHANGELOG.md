# Changelog

Notable changes are recorded here. Versions use CalVer `YYYY.ww.patch` (ISO week-year, week and within-week patch counter). Each edition begins at patch 0 in a new week, and increments for subsequent editions in that week.

## [Unreleased]
- No changes recorded yet.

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

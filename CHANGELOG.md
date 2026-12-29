# Changelog

Notable changes are recorded here. Versions use CalVer `YYYY.ww.patch` (ISO week-year, week and within-week patch counter). Each edition begins at patch 0 in a new week, and increments for subsequent editions in that week.

## [2026.53.3] - 2026-12-30

Expanded engineering reference edition: 63 chapter areas across 11 parts (previously 45 across 8). The catalog now contains 193 authored sheet sources, with a 221-page A4 layout including the 28-page alphabetical index of 1,518 canonical terms.

### Added
- **Mathematics and physics:** function behavior, solids and coordinate systems, fractals, calculus and transform tables, probability distributions, statistical inference, random processes, statistical mechanics, general relativity, atomic and quantum technology, particle physics and fundamental fields, black holes and cosmology.
- **Mechanical, electrical and control engineering:** expanded thermodynamics, heat transfer, viscous pipe flow, aerodynamics, hydraulic machines and power cycles; radio engineering, 19 sheets on electronics and component engineering, digital filter design, time-frequency analysis, modern, robust and predictive control, and Kalman filtering. New chapters cover machine elements, manufacturing, robotics, embedded systems and vehicle networks.
- **Chemistry, materials and nuclear engineering:** periodic table and applied chemistry, material properties, nuclear energy, nuclide maps and decay chains.
- **Computing and intelligent systems:** programming languages and compilers, networks and interfaces, software architecture and design patterns, software delivery, CI/CD, licenses, data centers, and machine learning with physical models.
- **Engineering working life:** economics, accounting, corporate finance, investing, strategy and operations, communication and project management, rhetoric and presenting, psychology and teamwork, negotiation and decision-making, ethics, innovation and entrepreneurship.
- **Compliance and safety:** product and vehicle approval, EMC, cybersecurity, data protection, conformity of production, part identification and labeling, machine and electrical safety, explosion protection (ATEX) and dangerous goods.
- **Reference appendices:** five drawing-symbol sheets spanning electrical, logic/software, mechanical, fluid-power and process/safety diagrams; five standards and regulations sheets with 261 listed entries, identifiers, descriptive titles (abridged where necessary) and explanations of their purpose.
- Shared, standard-library drawing tools `figkit.py` and `symbolkit.py`, supporting consistent monochrome curves, diagrams and symbol charts.

### Changed
- Reorganized the existing content into indexed, compact formula and reference cards, with a consistent black-and-white visual language, print-sized labels and reproducible SVG figures.
- Assigned unique sheet codes and card identifiers throughout, reorganized the parts, and moved physical constants, special functions and the alphabetical index to chapters 59, 60 and 63 respectively.
- Expanded the canonical term index and retained clickable printed-page references; validated catalog completeness and glossary reference resolution during CI.
- Added parallel figure regeneration while retaining checked-in figures and keeping authored Typst content independent of the generators.
- Updated the README, contributor guidance, technical references and source organization.

### Fixed
- Improved the rendering of subscripts in the alphabetical index and placed page references alongside entry titles.
- Standardized American English spelling in authored text while preserving official document titles.

### Removed
- Superseded figure generators and graphical assets; the earlier versions remain in Git history.

### Limitations
- All chapters are drafts, not an independently reviewed or certified engineering reference. Typical values and simplified diagrams are illustrative. Verify legal, regulatory, safety-critical, financial and engineering decisions against the applicable current authoritative sources and qualified expertise.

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

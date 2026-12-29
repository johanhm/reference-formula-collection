# Contributing

This project values accurate, compact and reproducible reference material. Use English, SI units, the shared A4 Typst style and a plot or useful technical diagram whenever a formula or physical relationship benefits from one.

## Propose a change
1. Open an issue for a missing concept or an erratum (include chapter/panel ID, evidence, and a proposed correction).
2. Make changes on a branch. Keep each contribution focused and cite authoritative sources in the relevant chapter's catalog record.
3. Edit the relevant Typst page and its associated reproducible vector figure/source where applicable. Keep terminology definitions canonical; mark draft and reviewed status honestly.
4. Update `catalog.json`, then run:
   ```sh
   python scripts/refresh_index.py
   python scripts/check_catalog.py
   python scripts/build_pdf.py
   ```
5. Figures are drawn with `scripts/figkit.py` in `scripts/generate_NN_*.py` and saved as `assets/chapters/NN/<card>.svg`. Labels print at about 7.5 pt. Cite other sheets by their code (`see 33C`), and give standards with their full official title in chapter 62.
6. Render and review every affected page. Check formula variables, dimensions, sign conventions, validity limits, links, and plot examples. State what was verified and any limitations.
7. Open a pull request with the rationale and rendered PDF evidence; the GitHub Actions build should pass.

Never commit the compiled PDF, local test environments, caches, personal data or proprietary materials. Contributions must be original or compatible with the project's applicable license and include required attributions.

## Release editions

The maintainer selects the next CalVer `YYYY.ww.patch` in `VERSION`, updates the version and date in `CITATION.cff`, and adds the dated matching section in `CHANGELOG.md`. Use the ISO week-year, with patch 0 for each new week and increment for additional editions in that week. A successful master build publishes an unpublished version once; do not overwrite published versions.

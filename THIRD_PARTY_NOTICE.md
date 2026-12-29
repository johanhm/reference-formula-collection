# Third-party notices

Reference Formula Collection contains original scientific explanations, mathematical notation, and generated plots/diagrams. The sources listed in [REFERENCES.md](REFERENCES.md) are further-reading and verification references; no guarantee of endorsement or official status is implied. Mathematical facts and scientific laws are not claimed as proprietary material.

## PDF build
The pinned `typst` Python distribution (0.15.2) is **typst-py**, a Python binding to the Typst compiler. Its source lockfile specifies Typst and typst-assets 0.15.1. The build uses the Apache-2.0 licensed binding and compiler; see:
- [typst-py](https://github.com/messense/typst-py/tree/v0.15.2), [binding license](licenses/typst-py-0.15.2-LICENSE.txt).
- [Typst compiler source](https://github.com/typst/typst/tree/v0.15.1) and [typst-assets 0.15.1](https://github.com/typst/typst-assets/tree/v0.15.1).
- [Exact asset notice](licenses/typst-assets-0.15.1-NOTICE.txt), retained verbatim from the upstream 0.15.1 tag. It lists all bundled asset attributions and terms, including fonts.

The PDF embeds or uses outlines of the compiler's built-in Libertinus Serif and New Computer Modern Math/Text fonts. Libertinus Serif uses OFL-1.1. New Computer Modern font terms are as stated in the exact Typst asset notice (GUST Font License / LPPL and applicable font exceptions). No separate claim is made over the embedded font software.

The build runs Python (PSF License, see [Python license](https://docs.python.org/3/license.html)) and official GitHub Actions pinned to commit SHAs in the workflow.

## Optional figure generation
The source repository contains generated SVGs, including glyph outlines. The generators optionally depend on:
- [NumPy 2.3.5](https://numpy.org/doc/stable/license.html), [license](licenses/numpy-2.3.5-LICENSE.txt).
- [Matplotlib 3.10.8](https://matplotlib.org/stable/project/license.html), [license](licenses/matplotlib-3.10.8-LICENSE.txt).
- [SciPy 1.17.0](https://scipy.org/), [license](licenses/scipy-1.17.0-LICENSE.txt).
- Matplotlib's [DejaVu](licenses/dejavu-fonts-LICENSE.txt) and [STIX](licenses/stix-fonts-LICENSE.txt) font notices for generated plot glyph outlines.

These libraries are tooling dependencies, not embedded Python programs shipped inside the PDF. The exact build-dependency SBOM and checksums are generated alongside each CI PDF. It is an inventory of this project's pinned tools, compiler binding, bundled asset dependency and optional plot tools, not a complete SBOM of the hosted runner OS or every feature-resolved Rust crate in the wheel; see the upstream Cargo.lock for that source dependency inventory.

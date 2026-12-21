# Matched-plane observations and the Wilson trace defect

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence may be sent to [robin@vaionex.com](mailto:robin@vaionex.com).

Research preprint · 21 December 2026 · 7 pages

[Read the PDF](https://github.com/Kohze/matched-plane-trace/releases/download/v1.1.0/MatchedPlane.pdf) · [LaTeX source](MatchedPlane.tex) · [BibTeX](MatchedPlane.bib) · [Source package](https://github.com/Kohze/matched-plane-trace/releases/download/v1.1.0/MatchedPlane-source.zip) · [Release](https://github.com/Kohze/matched-plane-trace/releases/tag/v1.1.0)

## Result and scope

We express a Wilson trace defect through matched Gaussian observations on opposite spatial planes. The formula integrates posterior cross covariances. We bound the low-precision contribution for isotropic SU(2) Wilson cubes, give a separate shared-sign example and estimate the high-precision remainder.

The intermediate precision range remains open. The finite examples and selected algebraic identities leave the full analytic problem unresolved.

## Reproduction

Compile `MatchedPlane.tex` in this directory with pdfLaTeX three times. The source is self-contained and uses the standard article class. The references are included in the file.

The [Lean source](MatchedPlane.lean) and [verification record](verification.txt) cover 11 named results on identities and bounds. They leave the full gauge argument to the paper. Run `lake update`, `lake exe cache get` and `lake env lean MatchedPlane.lean` from this folder to rebuild the checks. The Lean toolchain and mathlib revision are pinned.

[benchmarks.py](benchmarks.py) produces the [numerical data](benchmarks.json) behind the table. Use a disposable copy because it writes output beside the script. It requires CuPy, CUDA, NumPy and Matplotlib.

## Environment

A TeX distribution with pdfLaTeX, Latin Modern, the AMS packages, mathtools, geometry, hyperref, microtype, booktabs and TikZ suffices for the paper. Formal checks use Lean 4.34.1 with the mathlib revision pinned in the package. They cover selected results. A complete formalization of the manuscript remains open.

## Files and history

This edition is also part of the [21 December collection](https://github.com/Kohze/mathematics-manuscripts-2026-12-20/releases/tag/lattice-gauge-papers-2026-12-21). The collection and this paper release use identical PDFs and LaTeX sources. An [earlier edition](https://github.com/Kohze/matched-plane-trace/releases/tag/v1.0.0) remains available. This revision preserves the earlier project files, including its original figures or graphic-generation tools. The paper now uses monochrome tables. For the earlier build instructions and the project history see the [original guide](https://github.com/Kohze/matched-plane-trace/blob/v1.0.0/README.md).

The [repository manifest](SHA256SUMS) covers tracked files other than itself. The manifest on the release page covers the individual downloads. The source package has a separate manifest, and includes the paper as it appears in the collection. Run the following to verify the GitHub release attestation.

```sh
gh release verify v1.1.0 --repo Kohze/matched-plane-trace
```

## Disclosure

OpenAI tools assisted with mathematical development, computation and manuscript preparation. The original disclosures and qualifications are retained in the papers. These are research preprints. Independent mathematical review and assessment of priority remain outstanding.

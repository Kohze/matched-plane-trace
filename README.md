# Matched-plane observations and the Wilson trace defect

**Published research report** · 22 December 2026 · 7 pages · v1.1.1

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence may be sent to [robin@vaionex.com](mailto:robin@vaionex.com).

[Read the PDF](MatchedPlane.pdf) · [LaTeX source](MatchedPlane.tex) · [BibTeX](MatchedPlane.bib) · [Source archive](https://github.com/Kohze/matched-plane-trace/releases/download/v1.1.1/MatchedPlane-source.zip) · [Immutable release](https://github.com/Kohze/matched-plane-trace/releases/tag/v1.1.1) · [Zenodo](https://zenodo.org/records/25505276)

## Result and scope

We express a Wilson trace defect through matched Gaussian observations on opposite spatial planes. The formula integrates posterior cross covariances. We bound the low-precision contribution for isotropic SU(2) Wilson cubes, give a separate shared-sign example and estimate the high-precision remainder.

The intermediate precision range remains open. The finite examples and selected algebraic identities leave the full analytic problem unresolved.

## Reproduction

Compile `MatchedPlane.tex` in this directory with pdfLaTeX three times. The source is self-contained and uses the standard article class. The references are included in the file.

The [Lean source](MatchedPlane.lean) and [verification record](verification.txt) cover 11 named results on identities and bounds. They leave the full gauge argument to the paper. Run `lake update`, `lake exe cache get` and `lake env lean MatchedPlane.lean` from this folder to rebuild the checks. The Lean toolchain and mathlib revision are pinned.

[benchmarks.py](benchmarks.py) produces the [numerical data](benchmarks.json) behind the table. Use a disposable copy because it writes output beside the script. It requires CuPy, CUDA, NumPy and Matplotlib.

## Environment

A TeX distribution with pdfLaTeX, Latin Modern, the AMS packages, mathtools, geometry, hyperref, microtype, booktabs and TikZ suffices for the paper. Formal checks use Lean 4.34.1 with the mathlib revision pinned in the package. They cover selected results. A complete formalization of the manuscript remains open.

## Publication and verification

The authors published this report on 22 December 2026. This edition updates the publication details, citations and archival links. The mathematical results are unchanged from the [previous GitHub edition](https://github.com/Kohze/matched-plane-trace/releases/tag/v1.1.0).

Compile MatchedPlane.tex three times with pdfLaTeX. The archive includes the PDF, source, citation files and supporting material. See [CITATION.cff](CITATION.cff) for the preferred citation.

The repository and the release each have their own SHA256SUMS file. The source archive includes a manifest for its contents. To verify the GitHub release attestation, run

```sh
gh release verify v1.1.1 --repo Kohze/matched-plane-trace
```

## Disclosure

OpenAI tools assisted with mathematical development, computation and manuscript preparation. The report describes this assistance. Independent mathematical review and assessment of priority remain pending.

# Matched-plane observations and the Wilson trace defect

**Robin Gounder and Samuel Schmidt** · Preprint · 21 December 2026

[Manuscript (PDF)](MatchedPlane.pdf) · [LaTeX source](MatchedPlane.tex) · [Lean companion](MatchedPlane.lean) · [Version 1 release](https://github.com/Kohze/matched-plane-trace/releases/tag/v1.0.0)

The paper expresses a short-period trace defect as an integral of posterior cross covariances. The key is to give opposite spatial planes the **same Gaussian reading** and weight it by the square root of the joint output density on the diagonal.

For isotropic SU(2) Wilson cubes, the contribution up to precision $c n^{-3/4}$ vanishes for each fixed $c>0$ as the side length and inverse coupling tend to infinity. A spatially symmetric example with a shared sign shows that gauge symmetry alone permits a positive contribution at this scale. The example uses a global latent variable. We also obtain a bound on the high-precision remainder.

**The intermediate precision range is open.** These finite-volume results do not resolve the continuum Yang–Mills mass gap. This preprint and its supplements were prepared with OpenAI Codex and have not undergone independent peer review.

## Formal verification

The [verification record](verification.txt) contains the source hash, Lean version, Mathlib revision and 11 axiom reports. The Lean file checks selected inequalities, integration steps, the generator algebra, a geometric sum and a detection bound. Section 6 explains the scope. The full theorems, including the gauge and Wilson arguments, have not been formalized.

With elan and Git installed, run the following in the repository root.

```sh
lake update
lake exe cache get
lake env lean MatchedPlane.lean
```

## Numerical checks

[Benchmarks](benchmarks.py) · [Recorded values](benchmarks.json) · [Plot](benchmarks.png)

The three tests use a binary switch, a binary gauge square and the nonzero spatial momenta of a periodic free scalar field. They check normalizations and illustrate the matching weights. They are separate from the proof for interacting SU(2).

The recorded run used an NVIDIA GeForce RTX 4090, CuPy 13.6.0, NumPy 1.26.4 and Matplotlib 3.7.2. To repeat the run use a CUDA-compatible CuPy installation and run `python benchmarks.py`. The output files are overwritten. Quadrature errors are not certified.

## Rebuild the manuscript

The [vector figure](comparison.pdf) is included. To regenerate it from the supplied data without a GPU, run `python figure.py` with ReportLab installed. For the manuscript use a TeX installation with AMS packages, newtx, fancyhdr, microtype, booktabs and hyperref.

```sh
pdflatex -interaction=nonstopmode -halt-on-error MatchedPlane.tex
pdflatex -interaction=nonstopmode -halt-on-error MatchedPlane.tex
```

## Verify version 1

The release includes the paper, a source archive and SHA-256 digests. Check the release attestation with `gh release verify v1.0.0 --repo Kohze/matched-plane-trace`. To verify extracted files with GNU coreutils, run `sha256sum -c SHA256SUMS` before rebuilding.
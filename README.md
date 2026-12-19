# Courant-sharp eigenvalues on square flat tori

**Daniel Duncan** · Independent Researcher · ORCID [0009-0007-4983-5980](https://orcid.org/0009-0007-4983-5980) · [Research website](https://danielduncanresearch.com/)

[![Zenodo DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25402777.svg)](https://doi.org/10.5281/zenodo.25402777) · [CC BY 4.0](LICENSE)

**Keywords** · Nodal domains, Flat tori, Sum of squares, Courant's theorem, Courant-sharp eigenvalues, Spectral geometry, Laplacian eigenvalues, Courant's nodal domain theorem, Faber-Krahn inequality, Square flat torus, Jacobi's six-square theorem

[Paper (PDF)](courant-flat-tori.pdf) · [LaTeX source](courant-flat-tori.tex) · [Verification files](anc/README.md)

## Abstract

On the flat torus with all periods 2π, only 0 and 1 are Courant-sharp in each dimension at least two. I prove the result from dimension four on. Translation by half a period in every coordinate separates the spectrum according to the parity of the energy. In six dimensions Jacobi's formula for the number of representations by six squares puts the smaller of the two counts on the required side at every energy above one. The inequality persists on adding a coordinate. In dimensions four and five an averaged Dirichlet cutoff leaves a short calculation with integers.

## Main results

Number the eigenvalues from one with multiplicity, including zero when it occurs. A level is Courant-sharp if some real eigenfunction has as many nodal domains as the first index of the level.

**Theorem 1.** Give (ℝ/2πℤ)<sup>d</sup> its product metric. For every integer d ≥ 4 the Courant-sharp eigenvalues are exactly 0 and 1.

Léna proved the result in dimensions two and three. In dimension one every level is sharp. The first index of k² is 2k for k ≥ 1, and cos(kx) has just 2k nodal domains.

Translate by π in every coordinate. An eigenfunction of energy N picks up the sign (−1)<sup>N</sup>. From dimension six on, the count in the corresponding parity class excludes every N ≥ 2. In dimensions four and five a cutoff excludes N ≥ 28. Among the remaining energies above one the parity test misses just N = 17 in dimension four. There the first index is 1,282 and the cutoff gives fewer than 520 domains.

## Reproducing the verification

The checks ran with Python 3.14.2 and assertions enabled. Only the standard library is needed. Start at the repository root.

~~~sh
cd anc
python -B verify.py
~~~

A successful run ends with

~~~text
4 2368506197/137438953472
5 6906576976511/181375126732800
~~~

For energies 2 through 27 the parity test leaves just (17, 1282) in dimension four and nothing in dimensions five and six. The last two fractions are the partial sums used for the Bessel bounds in Section 5. The argument for all energies in six dimensions is in Section 3.

## Building the paper

Run pdfLaTeX twice from the repository root. The deposited PDF was built with pdfTeX 1.40.28.

~~~sh
pdflatex -no-shell-escape -halt-on-error courant-flat-tori.tex
pdflatex -no-shell-escape -halt-on-error courant-flat-tori.tex
~~~

## Repository contents

| File | Contents |
| --- | --- |
| [courant-flat-tori.pdf](courant-flat-tori.pdf) · [courant-flat-tori.tex](courant-flat-tori.tex) | Deposited manuscript and complete LaTeX source |
| [anc/README.md](anc/README.md) | Verification instructions and dependencies |
| [verify.py](anc/verify.py) | Square counts, divisor formulas, Bessel bounds and cutoff inequalities |

## Citation

Cite the [Zenodo version of the manuscript](https://doi.org/10.5281/zenodo.25402777).

~~~bibtex
@misc{duncan2026courantflattori,
  author       = {Duncan, Daniel},
  title        = {{Courant-sharp eigenvalues on square flat tori}},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25402777},
  url          = {https://doi.org/10.5281/zenodo.25402777},
  keywords     = {Nodal domains, Flat tori, Sum of squares, Courant's theorem, Courant-sharp eigenvalues, Spectral geometry, Laplacian eigenvalues, Courant's nodal domain theorem, Faber-Krahn inequality, Square flat torus, Jacobi's six-square theorem},
  copyright    = {Creative Commons Attribution 4.0 International}
}
~~~

## Related work by the author

- [Courant-sharp eigenvalues on reflection triangles](https://github.com/Vexpatrix/courant-reflection-triangles)
- [Courant-sharp Dirichlet eigenvalues on Weyl alcoves in dimensions three and four](https://github.com/Vexpatrix/courant-dirichlet-alcoves)
- [Courant-sharp eigenvalues on tetrahedra with Neumann faces](https://github.com/Vexpatrix/courant-neumann-faces)
- [Courant-sharp eigenvalues of the Dirichlet cube](https://github.com/Vexpatrix/courant-dirichlet-cubes)

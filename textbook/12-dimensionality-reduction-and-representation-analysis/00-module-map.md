# Module 12 — Dimensionality Reduction and Representation Analysis

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part IV · Working knowledge** · Planning map

## Objective

Choose a representation method by what it preserves and diagnose misleading conclusions from a low-dimensional view.

## Prerequisites and earlier modules

01 — Use covariance, eigenvectors and SVD. 09 — Understand kernels. 11 — Interpret latent Gaussian models.

## Syllabus coverage

**Topics** — PCA, SVD, whitening, probabilistic/kernel PCA, Johnson–Lindenstrauss, random projections, matrix factorization, high-dimensional distance, t-SNE, UMAP and representation geometry.

**Required practical work** — PCA by eigendecomposition/SVD and distance preservation.

## Provisional chapter sequence

1. **Principal directions** — Connect principal component analysis (PCA), covariance eigendecomposition, singular value decomposition (SVD) and matrix factorization.
2. **Changing the representation** — Compare whitening, probabilistic PCA and kernel PCA.
3. **Distance under compression** — Examine high-dimensional distance and how random projections relate to the Johnson–Lindenstrauss result.
4. **Reading a plot** — Contrast t-SNE and UMAP and distinguish visible groupings from evidence about representation geometry.

## Practice and verification

- **Implementation and experiment** — Implement PCA by eigendecomposition and SVD. In a notebook compare reconstructions and measure pairwise distance preservation across retained dimensions and random projection seeds.
- **Checks** — Verify centering, orthonormality and full-rank reconstruction. Compare subspaces when signs or tied directions differ. Handle zero variance before whitening and coincident points before computing ratios.
- **Visual plan** — Plot original versus projected distances with an equality line. Compare embeddings of the same observations across seeds to expose unstable neighborhoods.

## Exercises and deliverables

Compute a small covariance projection, diagnose a whitening failure and explain one distorted neighborhood. Submit a reconstruction and distance audit.

## Research connection

Does separation in a two-dimensional language-model embedding persist in the original representation? Specify the evidence needed before naming groups.

## Handoff

Carry the distance and neighborhood choices into clustering and assess whether apparent groups persist under those choices.

Previous · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md) · Next · [Clustering](../13-clustering/00-module-map.md)

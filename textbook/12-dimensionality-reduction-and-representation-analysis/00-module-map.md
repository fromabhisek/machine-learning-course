# Module 12 — Dimensionality Reduction and Representation Analysis

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-12) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 4 hours in the original plan · Provisional

## Objective

Choose a representation method by what it preserves and diagnose misleading conclusions from a low-dimensional view.

## Prerequisites and earlier modules

01 — Use covariance, eigenvectors and SVD. 09 — Understand kernels. 11 — Interpret latent Gaussian models.

## Provisional chapter sequence

### 01 Principal directions

Derive variance maximization on centred observations. Use the SVD to connect principal directions to matrix factorization and component choice.

**Scope** — Principal component analysis as variance maximization and as the singular value decomposition of centred data; component selection; matrix factorization.

### 02 Changing the representation

Compare whitening, probabilistic PCA and kernel PCA.

**Scope** — whitening; probabilistic PCA; kernel PCA.

### 03 Distance under compression

Contrast distance with cosine similarity as dimension grows. Use the Johnson–Lindenstrauss lemma to motivate a test of random projections.

**Scope** — the Johnson–Lindenstrauss lemma and random projections; distance and cosine similarity in high dimensions.

### 04 Reading a plot

Contrast t-SNE and UMAP and distinguish visible groupings from evidence about representation geometry.

**Scope** — t-SNE and UMAP, and the limits of their embeddings; geometric analysis of learned representations.

## Practice and verification

- **P1** — Principal component analysis by eigendecomposition and by singular value decomposition, verified to agree.
- **P2** — a Johnson–Lindenstrauss distance-preservation experiment.
- **P3** — t-SNE and UMAP through libraries, for comparison only.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Assert agreement between centred-data PCA by covariance eigendecomposition and SVD, allowing for signs and tied eigenspaces. Test Johnson–Lindenstrauss distance preservation over dimensions and seeds. Use library t-SNE and UMAP for comparison only.
- **Checks** — Verify centering, orthonormality and full-rank reconstruction. Compare subspaces when signs or tied directions differ. Handle zero variance before whitening and coincident points before computing ratios.
- **Visual plan** — Plot original versus projected distances with an equality line. Compare embeddings of the same observations across seeds to expose unstable neighborhoods.

## Exercises and deliverables

Compute a small covariance projection, diagnose a whitening failure and explain one distorted neighborhood. Submit a reconstruction and distance audit.

## Research connection

Does separation in a two-dimensional language-model embedding persist in the original representation? Specify the evidence needed before naming groups.

## Handoff

Carry the distance and neighborhood choices into clustering and assess whether apparent groups persist under those choices.

Previous · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md) · Next · [Clustering](../13-clustering/00-module-map.md)

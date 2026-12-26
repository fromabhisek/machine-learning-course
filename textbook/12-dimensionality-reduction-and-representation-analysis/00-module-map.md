# Module 12 — Dimensionality Reduction and Representation Analysis

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-12) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Choose a representation method by what it preserves and diagnose misleading conclusions from a low-dimensional view.
- Verify equivalent principal subspaces and explain when whitening is unstable.
- Measure whether a projected pattern survives in the original representation.

## Prerequisites and dependencies

01 — Use covariance, eigenvectors and SVD. 09 — Understand kernels. 11 — Interpret latent Gaussian models.

Use the spectral results from Module 01 directly. The new questions concern centering, dimension choice and preservation. Defer cluster assignment to Module 13.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 09](../09-kernel-methods-and-svm/00-module-map.md) · [Module 11](../11-probabilistic-models-and-latent-variables/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Working knowledge**. Require the selected calculations and justifications below, practical interpretation and the specified implementations. Use the examples as models for separate exercises with worked answers.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Principal directions and reconstruction | Entry skills | P1 |
| 02 · What changes with the representation? | 01 | — |
| 03 · Preserving distances | 01 | P2 |
| 04 · Interpreting embeddings | 02, 03 | P3 |

### 01 · Principal directions and reconstruction

Use centred observations so that the origin represents the sample mean.

#### 1.1 PCA as variance maximization

Derive the covariance eigenproblem from projected variance.

#### 1.2 PCA as the SVD of centred data

Identify directions and scores in the singular value decomposition of centred data.

#### 1.3 Matrix factorization

Interpret a low-rank reconstruction as matrix factorization.

#### 1.4 Component selection

Choose component count against retained variance or reconstruction requirements.

**Selected mathematics.** Derive variance maximization with a unit-length constraint and match covariance eigenvalues to squared singular values with the chosen sample divisor. Reuse the Module 01 approximation result.

**Planned worked example.** Centre a three-point cloud. Compute variance along two directions and compare the error after retaining one component.

**Independent exercise.** Explain how uncentred data can favor the mean direction. Give two equivalent answers for a repeated eigenvalue.

### 02 · What changes with the representation?

Separate a coordinate rescaling from a change of statistical model.

#### 2.1 Whitening

Specify a retained subspace and manage zero variance before whitening.

#### 2.2 Probabilistic PCA

Interpret probabilistic PCA using latent Gaussian variables and noise.

#### 2.3 Kernel PCA

Relate kernel PCA to the centred similarity matrix from a feature map.

**Selected mathematics.** Derive the covariance of whitened retained coordinates. Read the low-dimensional Gaussian model and identify why kernel centering is needed in feature space.

**Planned worked example.** Whiten a diagonal covariance and inspect a near-zero direction.

**Independent exercise.** Choose whether to retain a low-variance feature that predicts a rare outcome. Explain why a variance criterion alone is insufficient.

### 03 · Preserving distances

Compare a data-dependent projection with one chosen independently of the sample.

#### 3.1 Distance and cosine similarity in high dimensions

Interpret concentration of distance and cosine under explicit input assumptions.

#### 3.2 Johnson–Lindenstrauss lemma and random projections

Relate projection dimension, number of points and tolerated distortion.

**Selected mathematics.** Derive the expected squared norm after a suitably scaled random projection. State the Johnson–Lindenstrauss guarantee with its finite-set qualification and distinguish expectation from simultaneous preservation.

**Planned worked example.** Calculate cosine and Euclidean distance for equal-length and unequally scaled vectors. Compare two projected distance ratios.

**Independent exercise.** Find an example where a mean distortion hides a badly distorted pair. Explain the problem with coincident points.

### 04 · Interpreting embeddings

Judge a visual pattern against the original geometry before naming groups.

#### 4.1 t-SNE and UMAP, and the limits of their embeddings

Inspect library t-SNE and UMAP embeddings and their limits.

#### 4.2 Geometric analysis of learned representations

Test a proposed geometric claim on learned representations in the original space.

**Selected mathematics.** Compare local neighborhood overlap with global distance distortion. Interpret t-SNE and UMAP objectives at working depth without implementing their optimizers.

**Planned worked example.** Use a short neighbor list before and after projection. Count retained neighbors and compare with the apparent plot separation.

**Independent exercise.** Design a seed comparison that holds preprocessing fixed. Reject an inference about original group distances based on empty space in a plot.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Two PCA routes

**After chapter 01.** Implement both PCA routes on the same centred data. Compute principal directions by covariance eigendecomposition and by singular value decomposition. Compare explained variance and reconstruction.

**Verification.** Assert agreement with scikit-learn PCA and between methods under the same normalization. Compare projectors for complete tied eigenspaces and use sign-invariant checks. Avoid cutting a tied block in a uniqueness test.

### P2 Random distance preservation

**After chapter 03.** For a Johnson–Lindenstrauss distance experiment on a fixed finite set, vary target dimension and projection seed. Record maximum and typical relative distortion of squared pairwise distances for distinct points.

**Verification.** Use library pairwise distances as a reference. Verify scaling, omit zero-distance denominators explicitly and compare empirical success frequencies with the stated probabilistic claim.

### P3 Library embedding comparison

**After chapter 04.** Use library t-SNE and UMAP only. Compare neighborhood overlap across several fixed seeds on identical preprocessed points. Record all settings and justify the additional UMAP dependency by the syllabus requirement.

**Verification.** Check sample identity and neighborhood counts. Compare with original-space neighbors. Never require coordinates to agree between algorithms or runs.

## Visualization plan

**Static.** Plot original versus projected distances with an equality line. Compare embeddings of the same observations across seeds to expose unstable neighborhoods.

Interactive component-count control after chapter 1. Keep centred data and scale fixed. Pair reconstruction with discarded variance as retained dimension changes. For nonlinear comparison use static panels with matching point identities.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Does separation in a two-dimensional language-model embedding persist in the original representation? Specify the evidence needed before naming groups.

## Mastery assessment

Compute a small covariance projection, diagnose a whitening failure and explain one distorted neighborhood. Submit a reconstruction and distance audit.

**Transfer check.** Given two different-looking projections, justify the comparison metric, distinguish basis ambiguity from a changed subspace and report one geometric claim that survives independent checking.

## Handoff

Carry the distance and neighborhood choices into clustering and assess whether apparent groups persist under those choices.

Previous · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md) · Next · [Clustering](../13-clustering/00-module-map.md)

# Module 13 — Clustering

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-13) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 2 hours in the original plan · Provisional

## Objective

Select a clustering method whose assumptions match the intended notion of a group and evaluate stability without relying on a single plot.

## Prerequisites and earlier modules

01 — Use distances and symmetric eigendecomposition. 06 — Plan reproducible repeats. 12 — Evaluate representation and neighborhood choices.

## Provisional chapter sequence

### 01 Centroid groups

Alternate assignments and centroid updates to reduce the k-means objective. Compare initializations with k-means++.

**Scope** — k-means, its loss and alternating minimization; initialization and k-means++.

### 02 Other definitions of a cluster

Trace how linkage affects successive merges and contrast this with density-based clustering and noise labels.

**Scope** — hierarchical agglomerative clustering and linkage; DBSCAN.

### 03 Graph structure

Construct a similarity graph and graph Laplacian, then relate its eigenvectors to spectral clustering.

**Scope** — spectral clustering and the graph Laplacian in outline.

### 04 Assessing a partition

Compare silhouette and resampling stability when selecting the number of clusters.

**Scope** — the silhouette and stability-based selection of k.

## Practice and verification

- **P1** — k-means implemented from scratch.
- **P2** — the leading eigenvectors of a graph Laplacian computed on a small similarity graph.
- **P3** — DBSCAN, linkage and spectral clustering through scikit-learn.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Implement k-means from scratch. Compute leading eigenvectors on a small similarity graph using a symmetric eigensolver. For the unnormalized Laplacian, state the ordering and choose the smallest eigenvalues for spectral clustering. Use scikit-learn for DBSCAN, agglomerative linkage and spectral clustering.
- **Checks** — Compare with library k-means using matched initialization and labels up to permutation. Check nonincreasing k-means loss for standard updates, empty clusters, Laplacian row sums and eigenpair residuals. Compare partitions up to label permutation and repeated eigenspaces by their span.
- **Visual plan** — Show one fixed dataset under competing definitions of a group. Pair the graph with its partition to expose dependence on edge choices.

## Exercises and deliverables

Perform a centroid update, build a tiny Laplacian and interpret conflicting silhouette and stability results. Deliver the code, reference comparisons and a cluster stability report.

## Research connection

Are clusters of model errors stable across seeds and representations? Explain why stable partitions can still fail to identify meaningful failure categories.

## Handoff

Separate reproducibility of a partition from learning-theory claims about how algorithms generalize.

Previous · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · Next · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md)

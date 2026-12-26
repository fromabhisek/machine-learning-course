# Module 13 — Clustering

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part IV · Working knowledge** · Planning map

## Objective

Select a clustering method whose assumptions match the intended notion of a group and evaluate stability without relying on a single plot.

## Prerequisites and earlier modules

01 — Use distances and symmetric eigendecomposition. 06 — Plan reproducible repeats. 12 — Evaluate representation and neighborhood choices.

## Syllabus coverage

**Topics** — k-means, initialization, hierarchical clustering, DBSCAN, spectral clustering, graph Laplacian, silhouette and stability.

**Required practical work** — k-means and leading graph-Laplacian eigenvectors from scratch; library comparisons.

## Provisional chapter sequence

1. **Centroid groups** — Trace k-means and the consequences of initialization.
2. **Other definitions of a cluster** — Compare hierarchical clustering and density-based DBSCAN, including noise points.
3. **Graph structure** — Construct a similarity graph and graph Laplacian, then relate its eigenvectors to spectral clustering.
4. **Assessing a partition** — Compare silhouette values with stability across initializations and samples.

## Practice and verification

- **Implementation and experiment** — Implement k-means and compute the leading graph-Laplacian eigenvectors from scratch. Use a notebook for library comparisons on the same examples. Use the unnormalized Laplacian $L = D - W$, where $W$ is the symmetric similarity matrix and $D$ contains its row sums on the diagonal. Compute the eigenvectors with the smallest eigenvalues, equivalently the largest eigenvalues of $-L$, for spectral clustering. State how the constant direction is treated.
- **Checks** — Check nonincreasing k-means loss for standard updates, empty clusters, Laplacian row sums and eigenpair residuals. Compare partitions up to label permutation and repeated eigenspaces by their span.
- **Visual plan** — Show one fixed dataset under competing definitions of a group. Pair the graph with its partition to expose dependence on edge choices.

## Exercises and deliverables

Perform a centroid update, build a tiny Laplacian and interpret conflicting silhouette and stability results. Deliver the code, reference comparisons and a cluster stability report.

## Research connection

Are clusters of model errors stable across seeds and representations? Explain why stable partitions can still fail to identify meaningful failure categories.

## Handoff

Separate reproducibility of a partition from learning-theory claims about how algorithms generalize.

Previous · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · Next · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md)

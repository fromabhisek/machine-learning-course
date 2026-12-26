# Module 13 — Clustering

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-13) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 2 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Select a clustering method whose assumptions match the intended notion of a group and evaluate stability without relying on a single plot.
- Compare the assumptions behind centroid, density, hierarchical and graph-based groups.
- Select or withhold a cluster count using both separation and stability evidence.

## Prerequisites and dependencies

01 — Use distances and symmetric eigendecomposition. 06 — Plan reproducible repeats. 12 — Evaluate representation and neighborhood choices.

Use similarity and scaling decisions from Module 12. Introduce graph degrees and edges here without assuming probabilistic graphs from Module 15.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 06](../06-experimental-design-and-measurement-validity/00-module-map.md) · [Module 12](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Working knowledge**. Require the selected calculations and justifications below, practical interpretation and the specified implementations. Use the examples as models for separate exercises with worked answers.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Centroid partitions | Entry skills | P1 |
| 02 · Merges and density | 01 | — |
| 03 · Clusters in a graph | 02 | P2 |
| 04 · Choosing and checking a partition | 01, 02, 03 | P3 |

### 01 · Centroid partitions

State the distance and objective before comparing assignments.

#### 1.1 k-means, its loss and alternating minimization

Contrast minimizing the objective over assignments and over centroids.

#### 1.2 Initialization and k-means++

Compare random starts and squared-distance sampling in k-means++.

**Selected mathematics.** Derive the mean update from within-group squared loss. Justify why each ordinary assignment and update cannot increase that loss under fixed conventions.

**Planned worked example.** Perform one assignment and update on five points, then recalculate the loss.

**Independent exercise.** Choose two starts producing different partitions. Specify what to do if a cluster becomes empty.

### 02 · Merges and density

Examine shapes and noise that a fixed number of centroids can obscure.

#### 2.1 Hierarchical agglomerative clustering and linkage

Track hierarchical agglomerative merges and linkage choices.

#### 2.2 DBSCAN

Interpret DBSCAN density connectivity and noise assignments.

**Selected mathematics.** Compute single, complete and average linkage on a distance table. Read neighborhood counts under an explicit self-inclusion rule.

**Planned worked example.** Trace two merges on four points. Classify a point as core, border or noise for a stated radius and count threshold.

**Independent exercise.** Construct a chain that changes the preferred linkage. Explain how scaling a feature changes DBSCAN neighborhoods.

### 03 · Clusters in a graph

Use Module 12 neighborhood choices to construct a similarity graph.

#### 3.1 The graph Laplacian

Define similarity, degree and the graph Laplacian on a tiny graph.

#### 3.2 Spectral clustering in outline

Relate its low-frequency directions to a spectral clustering partition.

**Selected mathematics.** Derive the row sums and quadratic form of the unnormalized graph Laplacian. Verify a component indicator is a zero mode. Keep the spectral algorithm in outline.

**Planned worked example.** Construct two disconnected pairs of vertices. Add a weak edge and inspect the change in the small eigenvalues.

**Independent exercise.** Distinguish a graph construction decision from an eigensolver decision. Explain why comparing signed eigenvectors elementwise may fail.

### 04 · Choosing and checking a partition

Compare the evidence for a partition after specifying how it was obtained.

#### 4.1 Silhouette and stability-based selection of k

Compare silhouette and stability-based selection of k on the same observations.

**Selected mathematics.** Calculate silhouette from within-cluster and nearest other-cluster mean distances. Inspect agreement across runs without relying on label names.

**Planned worked example.** Compare a high-silhouette but unstable partition with a stable low-silhouette one.

**Independent exercise.** Specify which samples can be compared across resamples and how to treat noise. Give a reason to withhold a choice of k.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 K-means from scratch

**After chapter 01.** Implement assignment, centroid updates and stopping. Compare initializations with fixed seeds, including k-means++ starts. Document duplicate and empty-cluster policies.

**Verification.** Assert agreement with scikit-learn KMeans at matched starts on a nondegenerate example. Compare objective and partitions up to label permutation. Check loss after ordinary updates without reseeding.

### P2 Small similarity graph

**After chapter 03.** Build a symmetric nonnegative similarity matrix and the unnormalized Laplacian. Use a library eigensolver for its leading low-frequency directions, ordered by increasing eigenvalue. State how constant and repeated directions are handled.

**Verification.** Check symmetry, zero row sums, eigenpair residuals and the disconnected-component case. Compare repeated eigenspaces by projection rather than individual vectors.

### P3 Library partitions

**After chapter 04.** Use scikit-learn for DBSCAN, agglomerative clustering with selected linkages and spectral clustering. Match preprocessing and report each graph normalization. Compare silhouette and stability over valid choices of k.

**Verification.** Check noise handling, degenerate silhouette cases and label-invariant partition comparison. Avoid expecting a normalized library Laplacian to match an unnormalized one.

## Visualization plan

**Static.** Show one fixed dataset under competing definitions of a group. Pair the graph with its partition to expose dependence on edge choices.

Animate alternating assignments and centroid updates on one fixed sample and start. Mark changed labels and pair them with the objective trace. Static comparison panels show the other methods on identical observations.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Are clusters of model errors stable across seeds and representations? Explain why stable partitions can still fail to identify meaningful failure categories.

## Mastery assessment

Perform a centroid update, build a tiny Laplacian and interpret conflicting silhouette and stability results. Deliver the code, reference comparisons and a cluster stability report.

**Transfer check.** For a new dataset, justify a similarity choice, diagnose a fragile result and explain why cluster labels alone do not validate a proposed taxonomy of reasoning failures.

## Handoff

Separate reproducibility of a partition from learning-theory claims about how algorithms generalize.

Previous · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · Next · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md)

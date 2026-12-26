# Module 10 — Trees and Ensembles

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-10) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 5 hours in the original plan · Provisional

## Objective

Trace a prediction from individual splits through an ensemble and compare predictive gains with the reliability of feature importance.

## Prerequisites and earlier modules

02–04 — Use capacity, loss and held-out assessment. 06 — Design matched comparisons. 09 supplies a nonlinear baseline when useful.

## Provisional chapter sequence

### 01 Splitting a feature space

Compare how gain ratio and impurity affect an axis-parallel split. Trace the different decisions of ID3 and CART.

**Scope** — Tree representation and axis-parallel partitioning; entropy, information gain, gain ratio and the Gini index; ID3 and CART.

### 02 Controlling a tree

Inspect continuous thresholds and missing-value handling. Assess whether small changes to observations destabilize an interpretable tree.

**Scope** — pruning; continuous attributes and missing values; regression trees; interpretability and instability.

### 03 Averaging trees

Relate bootstrap sampling to out-of-bag error. Explain the variance floor from correlated learners and the role of random feature subsets.

**Scope** — Bagging and the bootstrap; out-of-bag error; variance reduction by averaging and the pairwise-correlation limit; random forests and random feature subsets; variable importance by impurity and by permutation.

### 04 Sequential correction

Contrast stagewise addition with functional gradient descent. Trace a squared-loss step and relate split gain and shrinkage to XGBoost tuning.

**Scope** — AdaBoost as stagewise additive modelling; gradient boosting as functional gradient descent; the XGBoost objective, split gain and shrinkage; practical tuning.

### 05 Combining predictions

Explain stacking and protect the second model from in-sample predictions.

**Scope** — stacking.

## Practice and verification

- **P1** — CART implemented from scratch.
- **P2** — gradient boosting for squared loss implemented from scratch.
- **P3** — both benchmarked against scikit-learn and XGBoost on one tabular dataset.
- **P4** — impurity importance compared with permutation importance.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Implement CART and squared-loss gradient boosting from scratch. Benchmark both against scikit-learn and XGBoost on one tabular dataset with common splits, metrics and tuning budgets. Compare impurity and permutation scores for the same features.
- **Checks** — Verify a hand-selected split, constant targets, missing-value policy and one residual update. Check OOB membership and out-of-fold predictions for stacking.
- **Visual plan** — Show how one split changes the partition and how successive fitted trees change residuals on fixed observations.

## Exercises and deliverables

Compute candidate gains, inspect a pruning choice and explain one disagreement in feature rankings. Deliver tested code and a benchmark table comparing both implementations with scikit-learn and XGBoost, including settings and limitations.

## Research connection

Do prompt length or formatting features predict a judge score through shortcuts? Distinguish predictive importance from causal influence.

## Handoff

Contrast combining predictors with explaining a data distribution through hidden mixture membership.

Previous · [Kernel Methods and Support Vector Machines](../09-kernel-methods-and-svm/00-module-map.md) · Next · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md)

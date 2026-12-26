# Module 10 — Trees and Ensembles

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part IV · Working knowledge** · Planning map

## Objective

Trace a prediction from individual splits through an ensemble and compare predictive gains with the reliability of feature importance.

## Prerequisites and earlier modules

02–04 — Use capacity, loss and held-out assessment. 06 — Design matched comparisons. 09 supplies a nonlinear baseline when useful.

## Syllabus coverage

**Topics** — tree partitions, entropy, information gain, Gini, ID3, CART, pruning, missing values, regression trees, bagging, OOB error, random forests, importance, AdaBoost, gradient boosting, XGBoost and stacking.

**Required practical work** — CART and squared-loss boosting from scratch, benchmarking and importance comparison.

## Provisional chapter sequence

1. **Splitting a feature space** — Connect tree partitions, entropy and information gain to ID3, then compare Gini impurity and classification and regression trees (CART).
2. **Controlling a tree** — Examine regression trees, pruning and missing values.
3. **Averaging trees** — Relate bagging, out-of-bag (OOB) error, random forests and feature importance.
4. **Sequential correction** — Compare AdaBoost, gradient boosting and XGBoost, tracing the squared-loss case.
5. **Combining predictions** — Explain stacking and protect the second model from in-sample predictions.

## Practice and verification

- **Implementation and experiment** — Implement CART and squared-loss boosting from scratch. Use a notebook to benchmark against library models on identical splits and compare impurity and permutation importance with correlated features.
- **Checks** — Verify a hand-selected split, constant targets, missing-value policy and one residual update. Check OOB membership and out-of-fold predictions for stacking.
- **Visual plan** — Show how one split changes the partition and how successive fitted trees change residuals on fixed observations.

## Exercises and deliverables

Compute candidate gains, inspect a pruning choice and explain one disagreement in feature rankings. Deliver tested code and a benchmark table with settings and limitations.

## Research connection

Do prompt length or formatting features predict a judge score through shortcuts? Distinguish predictive importance from causal influence.

## Handoff

Contrast combining predictors with explaining a data distribution through hidden mixture membership.

Previous · [Kernel Methods and SVM](../09-kernel-methods-and-svm/00-module-map.md) · Next · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md)

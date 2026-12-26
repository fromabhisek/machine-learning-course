# Module 3 — Linear and Logistic Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part I · Deep** · Planning map

## Objective

Fit continuous and categorical targets and justify a prediction rule under regularization, unequal class frequencies and unequal error costs.

## Prerequisites and earlier modules

01 — Use projections, the pseudo-inverse, derivatives and coordinate updates. 02 — Choose losses and tune penalties without touching test data.

## Syllabus coverage

**Topics** — linear basis models, likelihood, projection geometry, pseudo-inverse, ridge, Lasso, elastic net, logistic and softmax regression, IRLS, probes, generative/discriminative estimation, imbalance and cost-sensitive loss.

**Required practical work** — ridge, Lasso coordinate descent, logistic regression and a linear probe.

## Provisional chapter sequence

1. **Linear basis models** — Connect a feature expansion to projection geometry, the pseudo-inverse and a Gaussian likelihood.
2. **Penalized fits** — Contrast ridge shrinkage, Lasso sparsity and their combination in elastic net.
3. **Class probabilities** — Derive binary logistic and multiclass softmax regression from likelihood. Compare generative and discriminative estimation.
4. **Fitting logistic models** — Relate gradients to iteratively reweighted least squares (IRLS) and diagnose unstable fits.
5. **Using a fitted score** — Evaluate linear probes, class imbalance and cost-sensitive loss.

## Practice and verification

- **Implementation and experiment** — In a notebook implement ridge, Lasso coordinate descent and logistic regression, then train a linear probe on fixed features. Vary the penalty and class costs separately.
- **Checks** — Compare with library fits after matching intercept and loss scaling. Check a zero Lasso coefficient, a finite-difference gradient, extreme scores and softmax normalization.
- **Visual plan** — Compare coefficient paths on the same correlated features to show how shrinkage differs from exact zeros.

## Exercises and deliverables

Derive the ridge system and a Lasso coordinate update. Calculate one probability and a cost-based decision by hand. Submit solver comparisons and a held-out probe report.

## Research connection

Which feature information is linearly readable? Explain why successful decoding alone cannot establish how a language model uses that information.

## Handoff

Pass scores, probabilities, targets and split assignments to the evaluation module so threshold and metric choices can be audited.

Previous · [Generalization and Model Fitting](../02-generalization-and-model-fitting/00-module-map.md) · Next · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md)

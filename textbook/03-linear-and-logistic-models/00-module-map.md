# Module 3 — Linear and Logistic Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-03) · [Progress](../../progress.md)

**Part I · Deep** · 4 hours in the original plan · Provisional

## Objective

Fit continuous and categorical targets and justify a prediction rule under regularization, unequal class frequencies and unequal error costs.

## Prerequisites and earlier modules

01 — Use projections, the pseudo-inverse, derivatives and coordinate updates. 02 — Choose losses and tune penalties without touching test data.

## Provisional chapter sequence

### 01 Linear basis models

Derive the normal equations under Gaussian noise. Compare the projection with the minimum-norm coefficients when a basis is redundant.

**Scope** — Linear basis function models; least squares as maximum likelihood under Gaussian noise; the normal equations and their projection geometry; rank deficiency and the pseudo-inverse.

### 02 Penalized fits

Contrast ridge shrinkage, Lasso sparsity and their combination in elastic net.

**Scope** — ridge regression, the Lasso and elastic net; sparsity.

### 03 Class probabilities

Derive binary logistic probabilities and K-class softmax. Compare the sample requirements of generative and discriminative estimates under explicit assumptions.

**Scope** — logistic regression, its likelihood, gradient and Hessian; softmax regression for K classes; generative and discriminative estimation and their sample complexity.

### 04 Fitting logistic models

Use the likelihood gradient for descent on the negative log likelihood and the Hessian to explain iteratively reweighted least squares (IRLS).

**Scope** — iteratively reweighted least squares.

### 05 Using a fitted score

Fit a probe to fixed embeddings. Separate changing a decision threshold from changing the training loss.

**Scope** — linear probes fitted on learned representations; class imbalance, thresholding and cost-sensitive loss.

## Practice and verification

- **P1** — Ridge regression.
- **P2** — the Lasso by coordinate descent.
- **P3** — logistic regression by gradient descent.
- **P4** — a linear probe fitted on pre-computed embeddings.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Implement ridge regression, coordinate updates for the Lasso and gradient descent for logistic regression. Fit the linear probe on pre-computed embeddings without updating the underlying model.
- **Checks** — Compare with library fits after matching intercept and loss scaling. Check a zero Lasso coefficient, a finite-difference gradient, extreme scores and softmax normalization.
- **Visual plan** — Compare coefficient paths on the same correlated features to show how shrinkage differs from exact zeros.

## Exercises and deliverables

Derive the ridge system and a Lasso coordinate update. Calculate one probability and a cost-based decision by hand. Submit solver comparisons and a held-out probe report.

## Research connection

Which feature information is linearly readable? Explain why successful decoding alone cannot establish how a language model uses that information.

## Handoff

Pass scores, probabilities, targets and split assignments to the evaluation module so threshold and metric choices can be audited.

Previous · [Generalization and Model Fitting](../02-generalization-and-model-fitting/00-module-map.md) · Next · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md)

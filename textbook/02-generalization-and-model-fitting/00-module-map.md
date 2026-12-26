# Module 2 — Generalization and Model Fitting

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-02) · [Progress](../../progress.md)

**Part I · Deep** · 4 hours in the original plan · Provisional

## Objective

Choose a fitting procedure that can be justified on unseen data and explain why the lowest training loss can mislead.

## Prerequisites and earlier modules

01 — Compute expectations and sample averages, solve least squares and distinguish a fitted parameter from a population quantity.

## Provisional chapter sequence

### 01 From functions to fitting

Specify what is observed and what is predicted. Use candidate elimination as background for understanding inductive bias. Connect loss properties to empirical risk minimization (ERM).

**Scope** — Learning as function estimation; the supervised and unsupervised settings; hypothesis space and inductive bias; concept learning, version spaces and candidate elimination, as course background; empirical risk minimization; loss functions and their properties; discriminative and generative formulations.

### 02 Which data may influence which decision?

Protect the final test set and use training and validation error to distinguish underfitting from overfitting.

**Scope** — training, validation and test discipline; overfitting and underfitting.

### 03 Capacity and error

Vary model flexibility and separate bias, variance and irreducible noise under squared loss.

**Scope** — capacity and complexity; the bias–variance decomposition.

### 04 Controlling complexity

Compare penalty-based control with choosing among model classes by structural risk minimization.

**Scope** — regularization; structural risk minimization.

### 05 Limits of the simple picture

Examine the assumptions behind no-free-lunch arguments and when double descent can arise.

**Scope** — the no-free-lunch theorem; double descent.

## Practice and verification

- **P1** — Bias–variance curves estimated by resampling.
- **P2** — a learning curve over training-set size.
- **P3** — a regularization sweep spanning underfitting to overfitting.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Resample from a known function at fixed input locations and estimate squared bias and variance separately across capacity. Change training size for the learning curve. Sweep the penalty far enough to exhibit both fitting regimes, reserving test data for final assessment.
- **Checks** — Verify disjoint splits, a hand-computed loss and reproducible draws. Compare runs with shared data across settings. A second descent need not appear in every run.
- **Visual plan** — Plot resampled bias–variance curves, then training and validation loss against size, capacity and penalty in separate panels. Keep the other settings fixed to distinguish their effects.

## Exercises and deliverables

Derive the squared-loss decomposition, diagnose a tuning decision that used the test set and defend a choice on a fresh sample. Submit the curve study and a split log.

## Research connection

If prompt variants recur across partitions, what kind of generalization can the reported result support?

## Handoff

Carry a fixed split and a loss into explicit linear and probabilistic models. Separate changes to the model from changes to evaluation.

Previous · [Mathematical Foundations](../01-mathematical-foundations/00-module-map.md) · Next · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md)

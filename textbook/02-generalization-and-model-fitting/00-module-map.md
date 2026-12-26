# Module 2 — Generalization and Model Fitting

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part I · Deep** · Planning map

## Objective

Choose a fitting procedure that can be justified on unseen data and explain why the lowest training loss can mislead.

## Prerequisites and earlier modules

01 — Compute expectations and sample averages, solve least squares and distinguish a fitted parameter from a population quantity.

## Syllabus coverage

**Topics** — learning as function estimation, ERM, loss, train/validation/test discipline, overfitting, capacity, bias–variance, regularization, structural risk, no-free-lunch and double descent.

**Required practical work** — resampling curves, learning curves and regularization sweeps.

## Provisional chapter sequence

1. **From functions to fitting** — Specify inputs, outputs and loss. Derive empirical risk minimization (ERM) as optimization of a sample average.
2. **Which data may influence which decision?** — Separate training, validation and final testing before diagnosing overfitting.
3. **Capacity and error** — Vary model flexibility and separate bias, variance and irreducible noise under squared loss.
4. **Controlling complexity** — Compare regularization with selecting among model classes by structural risk.
5. **Limits of the simple picture** — Examine the assumptions behind no-free-lunch arguments and when double descent can arise.

## Practice and verification

- **Implementation and experiment** — Use one notebook to generate repeated samples from a known function. Build resampling curves at fixed sample size, learning curves across training sizes and regularization sweeps at fixed capacity. Select on validation data before final testing.
- **Checks** — Verify disjoint splits, a hand-computed loss and reproducible draws. Compare runs with shared data across settings. A second descent need not appear in every run.
- **Visual plan** — Plot training and validation loss against size, capacity and penalty in separate panels. Keep the other settings fixed to distinguish their effects.

## Exercises and deliverables

Derive the squared-loss decomposition, diagnose a tuning decision that used the test set and defend a choice on a fresh sample. Submit the curve study and a split log.

## Research connection

If prompt variants recur across partitions, what kind of generalization can the reported result support?

## Handoff

Carry a fixed split and a loss into explicit linear and probabilistic models. Separate changes to the model from changes to evaluation.

Previous · [Mathematical Foundations](../01-mathematical-foundations/00-module-map.md) · Next · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md)

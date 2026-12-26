# Module 5 — Uncertainty, Calibration and Conformal Prediction

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-05) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Provisional

## Objective

Report uncertainty around estimates, evaluate probability reliability and construct prediction sets under stated assumptions.

## Prerequisites and earlier modules

01 — Use sampling distributions and conditioning. 04 — Produce held-out forecasts and distinguish scoring from calibration.

## Provisional chapter sequence

### 01 Uncertainty in an estimate

Report a proportion with its interval. Compare the three binomial constructions near zero and one and justify the bootstrap resampling unit.

**Scope** — Sampling error in an estimated proportion; Wald, Wilson and Clopper–Pearson intervals; bootstrap confidence intervals; reporting a rate with its interval.

### 02 Sources of variation

Separate seed, prompt and order variance with controlled repeats.

**Scope** — variance across random seeds, prompts and orderings.

### 03 Reliability

Contrast accuracy and reliability. Repeat the expected calibration error calculation under different bins.

**Scope** — Calibration as distinct from accuracy; reliability diagrams; expected calibration error and binning artefacts.

### 04 Recalibration

Compare Platt, isotonic and temperature scaling on separate calibration data.

**Scope** — Platt scaling, isotonic regression and temperature scaling.

### 05 Prediction sets

Establish the exchangeability assumption, derive the adjusted conformal quantile and compare split and full approaches.

**Scope** — Exchangeability and distribution-free marginal coverage; the conformal quantile adjustment; split and full conformal prediction.

### 06 Adaptive sets and regression

Compare adaptive sets for classification and conformalized quantile regression for continuous targets. Identify which guarantee needs reconsideration under shift.

**Scope** — adaptive prediction sets; conformalized quantile regression; conformal prediction under covariate shift.

## Practice and verification

- **P1** — Wald, Wilson and Clopper–Pearson intervals for an observed success rate.
- **P2** — a bootstrap confidence interval.
- **P3** — a reliability diagram before and after temperature scaling.
- **P4** — split conformal prediction with empirical coverage measured against the target level.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Use one success count for all three rate intervals and a bootstrap interval. Compare reliability before and after temperature scaling with fixed bins. Measure the fraction covered by split conformal sets against the nominal target. Keep calibration and final evaluation data separate.
- **Checks** — Check a tiny enumerated bootstrap, empty bins, ties and the finite-sample conformal quantile including the small-sample boundary. Repeat coverage experiments with and without shift.
- **Visual plan** — Plot reliability diagrams before and after temperature scaling using the same bin boundaries and evaluation cases. Show bin counts. Compare coverage and set size across controlled shifts with the rule fixed.

## Exercises and deliverables

Calculate a bootstrap standard error, ECE and one prediction set. Explain the difference between a parameter interval and prediction coverage. Submit an uncertainty report with assumptions.

## Research connection

When several judgments share a prompt, what does resampling individual judgments miss? Explain the limits of marginal coverage for a safety subgroup.

## Handoff

Use the identified sources of variation and uncertainty estimates to plan comparisons and validate measurement procedures.

Previous · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md) · Next · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md)

# Module 5 — Uncertainty, Calibration and Conformal Prediction

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part II · Deep** · Planning map

## Objective

Report uncertainty around estimates, evaluate probability reliability and construct prediction sets under stated assumptions.

## Prerequisites and earlier modules

01 — Use sampling distributions and conditioning. 04 — Produce held-out forecasts and distinguish scoring from calibration.

## Syllabus coverage

**Topics** — confidence intervals, bootstrap, seed/prompt/order variance, reliability diagrams, ECE, Platt/isotonic/temperature scaling, conformal prediction, prediction sets and covariate shift.

**Required practical work** — intervals, bootstrap, calibration and split conformal coverage.

## Provisional chapter sequence

1. **Uncertainty in an estimate** — Construct confidence intervals and bootstrap distributions. Identify the resampling unit.
2. **Sources of variation** — Separate seed, prompt and order variance with controlled repeats.
3. **Reliability** — Read reliability diagrams and calculate expected calibration error (ECE) under different bins.
4. **Recalibration** — Compare Platt, isotonic and temperature scaling on separate calibration data.
5. **Prediction sets** — Derive the split conformal rule and investigate coverage when the input distribution changes under covariate shift.

## Practice and verification

- **Implementation and experiment** — Use a notebook to compute intervals and a seeded bootstrap, fit calibration transformations and evaluate split conformal coverage and set size. Use separate data for model fitting, recalibration, conformal scoring and final assessment.
- **Checks** — Check a tiny enumerated bootstrap, empty bins, ties and the finite-sample conformal quantile including the small-sample boundary. Repeat coverage experiments with and without shift.
- **Visual plan** — Plot bin counts with observed rates against predicted probabilities. Compare coverage and set size across controlled shifts with the rule fixed.

## Exercises and deliverables

Calculate a bootstrap standard error, ECE and one prediction set. Explain the difference between a parameter interval and prediction coverage. Submit an uncertainty report with assumptions.

## Research connection

When several judgments share a prompt, what does resampling individual judgments miss? Explain the limits of marginal coverage for a safety subgroup.

## Handoff

Use the identified sources of variation and uncertainty estimates to plan comparisons and validate measurement procedures.

Previous · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md) · Next · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md)

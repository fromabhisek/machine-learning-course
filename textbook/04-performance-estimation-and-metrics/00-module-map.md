# Module 4 — Performance Estimation and Metrics

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part II · Deep** · Planning map

## Objective

Estimate performance for a specified deployment question while separating model selection from final assessment.

## Prerequisites and earlier modules

02 — Enforce split discipline and reason about selection. 03 — Distinguish continuous predictions, class scores, probabilities and decisions.

## Syllabus coverage

**Topics** — hold-out, k-fold, LOOCV, nested CV, leakage, contamination, selection bias, classification metrics, ROC/PR, AUC, proper scoring rules, calibration-related metrics and regression metrics.

**Required practical work** — direct k-fold/nested CV, curves and leakage case study.

## Provisional chapter sequence

1. **Estimating performance** — Compare hold-out, k-fold and leave-one-out cross-validation (LOOCV).
2. **Selection and contamination** — Trace leakage and selection bias, then separate inner selection from outer evaluation with nested cross-validation.
3. **Decisions and rankings** — Calculate classification metrics and sweep thresholds for receiver operating characteristic (ROC) and precision–recall (PR) curves and their areas (AUC).
4. **Probability forecasts** — Explain proper scoring rules and distinguish calibration-related metrics from ranking quality.
5. **Continuous targets** — Compare regression metrics under different error costs.

## Practice and verification

- **Implementation and experiment** — Build k-fold and nested evaluation loops directly in a notebook. Construct curves from scores and run a leakage case study holding the model fixed while moving preprocessing inside each training fold.
- **Checks** — Check outer test membership, separation from inner folds and one prediction per held-out case per pass. Compare with library metrics on ties and document undefined single-class cases.
- **Visual plan** — Show a fold diagram and paired ROC and PR curves. Use identical scores and vary thresholds so each point corresponds to a decision.

## Exercises and deliverables

Calculate a confusion table and a regression error by hand. Trace a contaminated pipeline and repair it. Submit fold records, a metric rationale and a before-and-after leakage report.

## Research connection

Could near-duplicate reasoning prompts inflate a safety benchmark score? Identify the group that must remain intact when splitting.

## Handoff

Keep held-out probabilities and group identifiers for studying sampling uncertainty, calibration and prediction sets.

Previous · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md) · Next · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)

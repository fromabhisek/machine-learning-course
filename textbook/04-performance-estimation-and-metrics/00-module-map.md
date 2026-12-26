# Module 4 — Performance Estimation and Metrics

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-04) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Provisional

## Objective

Estimate performance for a specified deployment question while separating model selection from final assessment.

## Prerequisites and earlier modules

02 — Enforce split discipline and reason about selection. 03 — Distinguish continuous predictions, class scores, probabilities and decisions.

## Provisional chapter sequence

### 01 Estimating performance

Compare the variance of a single hold-out estimate with cross-validation designs. Justify the number and composition of folds.

**Scope** — Hold-out estimation and the variance of its estimate; k-fold and leave-one-out cross-validation; the choice of k; stratification.

### 02 Selection and contamination

Keep group and temporal constraints in both loops. Distinguish the estimate used to select hyperparameters from the outer estimate of the selected procedure.

**Scope** — repeated and nested cross-validation; cross-validation for model selection and hyperparameter search; data leakage, group structure and temporal ordering; benchmark contamination; selection versus estimation; selection bias from a reused validation set.

### 03 Decisions and rankings

Calculate decisions from a confusion matrix, then sweep raw scores. Interpret the area under each curve in its own terms.

**Scope** — Accuracy under class imbalance; precision, recall and the F measures; ROC and precision–recall curves; AUC and its interpretation; confusion-matrix measures.

### 04 Probability forecasts

Use log loss and the Brier score to distinguish proper scoring from ranking. Separate calibration error from refinement.

**Scope** — proper scoring rules; log loss and the Brier score; the calibration–refinement decomposition.

### 05 Continuous targets

Compare regression metrics under different error costs.

**Scope** — regression metrics and outlier sensitivity.

## Practice and verification

- **P1** — k-fold and nested cross-validation implemented directly.
- **P2** — ROC and precision–recall curves computed from raw scores.
- **P3** — a worked case in which leakage inflates reported accuracy.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Write both evaluation loops directly. Sweep thresholds over raw scores for both curves. Compare accuracy with deliberately leaked preprocessing and with a clean training-only pipeline on the same folds. Report the inflation.
- **Checks** — Check outer test membership, separation from inner folds and one prediction per held-out case per pass. Compare with library metrics on ties and document undefined single-class cases.
- **Visual plan** — Show a fold diagram and paired ROC and PR curves. Use identical scores and vary thresholds so each point corresponds to a decision.

## Exercises and deliverables

Calculate a confusion table and a regression error by hand. Trace a contaminated pipeline and repair it. Submit fold records, a metric rationale and a before-and-after leakage report.

## Research connection

Could near-duplicate reasoning prompts inflate a safety benchmark score? Identify the group that must remain intact when splitting.

## Handoff

Keep held-out probabilities and group identifiers for studying sampling uncertainty, calibration and prediction sets.

Previous · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md) · Next · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)

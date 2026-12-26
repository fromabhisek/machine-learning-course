# Module 4 — Performance Estimation and Metrics

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-04) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Estimate performance for a specified deployment question while separating model selection from final assessment.
- Implement a split design that matches the deployment unit.
- Distinguish threshold, ranking, probability and regression conclusions for the same predictions.

## Prerequisites and dependencies

02 — Enforce split discipline and reason about selection. 03 — Distinguish continuous predictions, class scores, probabilities and decisions.

Reuse the empirical-risk target from Module 02 and the stored outputs from Module 03. Estimate performance here and reserve interval construction for Module 05.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 02](../02-generalization-and-model-fitting/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · What is being estimated? | Entry skills | — |
| 02 · Designing folds | 01 | — |
| 03 · Selection inside evaluation | 02 | P1 |
| 04 · Class decisions and rankings | 01 | P2, P3 |
| 05 · Probability forecasts | 04 | — |
| 06 · Continuous outcomes | 01 | — |

### 01 · What is being estimated?

Specify a target population and sampling unit before assigning folds.

#### 1.1 Hold-out estimation and the variance of its estimate

Separate uncertainty in test outcomes from variability in the fit.

#### 1.2 Data leakage, group structure and temporal ordering

Enforce group boundaries, temporal order and training-only preprocessing.

#### 1.3 Benchmark contamination

Audit overlap between benchmark material and prior exposure independently of split leakage.

**Derivations and proof goals.** Derive the variance of a hold-out mean conditional on a fixed fitted model and independent cases. Decompose variation due to the split and the training procedure.

**Planned worked example.** Calculate a hold-out estimate and conditional standard error from eight binary outcomes. Repeat the count with paired paraphrases treated as groups.

**Independent exercise.** Identify the population targeted by a future-time evaluation and why random row assignment could overstate performance.

### 02 · Designing folds

Compare designs on the same eligible observations.

#### 2.1 k-fold and leave-one-out cross-validation

Identify the training sizes and reuse of observations for k-fold and leave-one-out evaluation.

#### 2.2 Choice of k

Compare computational cost, training-size bias and dependence as k changes.

#### 2.3 Stratification

Distinguish preserving class proportions from preserving independent units.

**Derivations and proof goals.** Derive a size-weighted aggregate of fold losses. Use the covariance terms in the variance of a sum to show why overlapping training sets complicate uncertainty estimates.

**Planned worked example.** Partition eleven observations into unequal folds. Compare averaging fold means with pooling predictions.

**Independent exercise.** Construct a class too rare for every fold to contain a positive case. Defend a feasible design in the presence of groups.

### 03 · Selection inside evaluation

Separate the procedure being chosen from the observations used to evaluate it.

#### 3.1 Selection versus estimation

Define the target as a fixed rule or a complete selection procedure.

#### 3.2 Cross-validation for model selection and hyperparameter search

Place preprocessing, search and refitting in the correct loop.

#### 3.3 Selection bias from a reused validation set

Track adaptive reuse of a validation set.

#### 3.4 Repeated and nested cross-validation

Distinguish repeats that measure split variability from nesting that isolates selection.

**Derivations and proof goals.** Prove the expected minimum of noisy validation losses is at most the minimum of their expectations. State when the inequality is strict and what nested evaluation estimates.

**Planned worked example.** Trace two settings through an inner search and an outer assessment. Mark each observation used in each decision.

**Independent exercise.** Construct a repeated split design that still leaks through model selection. Repair it without increasing the search budget.

### 04 · Class decisions and rankings

With out-of-sample scores available, determine what the summary rewards.

#### 4.1 Confusion-matrix measures

Fix the positive class, confusion-matrix orientation and denominators.

#### 4.2 Accuracy under class imbalance

Evaluate majority prediction under rare positive outcomes.

#### 4.3 Precision, recall and the F measures

Compare precision, recall and the relative weight of missed cases in F measures.

#### 4.4 ROC and precision–recall curves

Sweep thresholds once to build both ROC and precision–recall curves.

#### 4.5 AUC and its interpretation

Interpret ROC area separately from precision–recall area and specify interpolation.

**Derivations and proof goals.** Derive rates from joint counts, the precision dependence on prevalence and the F family. Prove the pair-ranking interpretation of ROC area with half credit for ties. Contrast PR area conventions.

**Planned worked example.** Use six raw scores with a tie. Tabulate thresholds and calculate operating points including the endpoints.

**Independent exercise.** Change prevalence while holding conditional rates fixed. Construct a high-accuracy rule that misses every positive case.

### 05 · Probability forecasts

Ranking does not determine whether the reported probability is credible.

#### 5.1 Proper scoring rules

State what truthful probability reporting means in expectation.

#### 5.2 Log loss and the Brier score

Compare quadratic and logarithmic penalties near the boundaries.

#### 5.3 Calibration–refinement decomposition

Distinguish systematic miscalibration from outcome variation conditional on forecasts.

**Derivations and proof goals.** Prove strict propriety of the binary Brier and logarithmic scores by minimizing expected loss. Derive calibration and refinement terms by conditioning on the forecast.

**Planned worked example.** Score two forecasts with identical ordering but different confidence. Group repeated forecast values and recover the Brier score from its components.

**Independent exercise.** Construct a monotone transformation that preserves ROC area while worsening probability loss. Explain what binning changes.

### 06 · Continuous outcomes

Choose the error scale before comparing regression results.

#### 6.1 Regression metrics and outlier sensitivity

Compare mean absolute error, mean squared error and its square root under an outlier.

**Derivations and proof goals.** Derive conditional mean and median optimality for squared and absolute error. Compare averaging fold root errors with taking the root after pooling.

**Planned worked example.** Change one residual in a five-case sample and recalculate absolute and squared summaries in their proper units.

**Independent exercise.** Recommend a metric for a heavy-tailed target and show a case where the model ranking reverses.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Direct fold construction

**After chapter 03.** Use the loss from Module 02. Implement k-fold and nested evaluation loops. Log split indices, training-only transforms, inner winners and outer predictions.

**Verification.** Assert disjointness, one outer prediction per eligible item per pass and no access to outer targets during search. Compare with scikit-learn on identical supplied folds and tie rules.

### P2 Ranking from raw scores

**After chapter 04.** Sort raw scores, group ties and accumulate both curves, including endpoints. Report the area convention used.

**Verification.** Compare ROC and precision–recall coordinates with scikit-learn after matching order and dropped thresholds. Verify the treatment of missing classes and distinguish average precision from trapezoidal area.

### P3 Leakage demonstration

**After chapter 04.** Use a controlled duplicate-family example to contrast row splitting with family splitting. Separately compare global feature selection with fold-local selection on identical splits.

**Verification.** Quantify inflated accuracy and its change after repair. Check group overlap explicitly. Distinguish a changed prediction target from leakage caused by fitting preprocessing on held-out data.

## Visualization plan

**Static.** Show a fold diagram and paired ROC and PR curves. Use identical scores and vary thresholds so each point corresponds to a decision.

Interactive threshold sweep after chapter 4. Keep scores and labels fixed. Move all tied cases together and highlight the paired operating points and confusion counts.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Could near-duplicate reasoning prompts inflate a safety benchmark score? Identify the group that must remain intact when splitting.

## Mastery assessment

Calculate a confusion table and a regression error by hand. Trace a contaminated pipeline and repair it. Submit fold records, a metric rationale and a before-and-after leakage report.

**Transfer check.** Audit a supplied leaderboard result. Reproduce the split logic, identify one source of optimism and defend a metric under a changed base rate. Explain exactly which selection procedure the reported estimate covers.

## Handoff

Keep held-out probabilities and group identifiers for studying sampling uncertainty, calibration and prediction sets.

Previous · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md) · Next · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)

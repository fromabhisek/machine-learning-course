# Module 5 — Uncertainty, Calibration and Conformal Prediction

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-05) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Distinguish a confidence statement about a rate from a guarantee for a new response.
- Match an interval to its sampling unit and uncertainty source.
- Evaluate recalibration and marginal set coverage on separate data and explain which guarantees survive a shift.

## Prerequisites and dependencies

01 — Use sampling distributions and conditioning. 04 — Produce held-out forecasts and distinguish scoring from calibration.

Use Module 01 for probability, the binomial law and resampling, and Module 03 for logits. Introduce exchangeability and quantiles here. Module 08 will generalize the density-ratio argument beyond coverage.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 04](../04-performance-estimation-and-metrics/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · A measured proportion | Entry skills | P1 |
| 02 · Which units vary? | 01 | P2 |
| 03 · Reliability and its measurement | 01 | — |
| 04 · Recalibration | 03 | P3 |
| 05 · Prediction sets and ranks | 01 | — |
| 06 · Adapting the output and revisiting assumptions | 04, 05 | P4 |

### 01 · A measured proportion

Identify the event, denominator and repeated-sampling experiment first.

#### 1.1 Sampling error in an estimated proportion

Distinguish an observed fraction from the unknown rate.

#### 1.2 Wald and Wilson intervals

Compare normal and score-based approximations, including their behavior at zero.

#### 1.3 Clopper–Pearson intervals

Interpret equal-tailed exact limits and one-sided boundary conventions.

#### 1.4 Reporting a rate with its interval

Report numerator, denominator, independence assumptions, method and confidence level together.

**Derivations and proof goals.** Derive the binomial variance and Wald approximation. Invert the score inequality for Wilson and binomial tail tests for Clopper–Pearson. Justify conservative coverage from discreteness.

**Planned worked example.** Compare zero successes out of ten with five out of ten. Trace how each interval treats a boundary.

**Independent exercise.** Enumerate possible counts for a small sample and evaluate coverage at a chosen true rate. Explain why an observed interval cannot guarantee subgroup performance.

### 02 · Which units vary?

Decide which random process an uncertainty statement describes.

#### 2.1 Variance across random seeds, prompts and orderings

Separate crossed and nested sources of variation in the evaluation design.

#### 2.2 Bootstrap confidence intervals

Match the resampling unit to the reporting target and inspect bootstrap interval endpoints.

**Derivations and proof goals.** Derive a variance decomposition by conditioning on prompts and on seeds in a specified design. Reuse the Module 01 bootstrap mechanism to construct percentile limits and explain its failure for a degenerate sample.

**Planned worked example.** Resample four prompt families with two related answers each. Compare family-level and row-level intervals.

**Independent exercise.** Design repeated runs that isolate order variation. Diagnose a study where seed and prompt set always change together.

### 03 · Reliability and its measurement

Move from uncertainty about an aggregate rate to probabilities attached to individual cases.

#### 3.1 Calibration as distinct from accuracy

Compare correctness of decisions with reliability of stated probabilities.

#### 3.2 Reliability diagrams

Read bin support and the diagonal on a reliability diagram.

#### 3.3 Expected calibration error and binning artefacts

Analyze sensitivity to bin boundaries, counts and cancellation.

**Derivations and proof goals.** Formalize calibration as a conditional expectation. Derive binned expected calibration error and prove by example that merging bins can conceal opposing errors.

**Planned worked example.** Group eight predictions into two bins and then one. Recompute observed frequencies, confidence and weighted absolute gaps.

**Independent exercise.** Construct equal-accuracy forecasts with different reliability. Explain the effect of empty and sparsely populated bins.

### 04 · Recalibration

Separate fitting a correction from testing its effect.

#### 4.1 Platt scaling and isotonic regression

Compare a fitted sigmoid with a monotone step function.

#### 4.2 Temperature scaling

Fit a shared positive temperature while preserving the predicted class.

**Derivations and proof goals.** Write the Platt likelihood and isotonic monotonicity constraints. Derive the temperature objective from scaled logits and prove positive temperature preserves within-example class order.

**Planned worked example.** Pool an adjacent monotonicity violation by hand and rescale a three-class logit vector at two temperatures.

**Independent exercise.** Choose a method for limited calibration data and explain how reuse of the evaluation labels biases the result.

### 05 · Prediction sets and ranks

Define the object to be covered before claiming a guarantee.

#### 5.1 Exchangeability and distribution-free marginal coverage

Distinguish marginal validity from conditional validity and state the role of exchangeability.

#### 5.2 Conformal quantile adjustment

Translate the target miscoverage into an adjusted order statistic.

#### 5.3 Split and full conformal prediction

Compare split calibration with full candidate-wise recomputation.

**Derivations and proof goals.** Prove the exchangeable rank argument for split conformal coverage. Derive the ceiling adjustment and the infinite-cutoff case. Explain ties and the symmetry required for full conformal prediction.

**Planned worked example.** Sort nine calibration scores, select a cutoff and check the prediction set. Repeat with a target beyond the largest usable rank.

**Independent exercise.** Construct marginal coverage with poor conditional coverage. Explain why candidate-dependent refitting can preserve symmetry.

### 06 · Adapting the output and revisiting assumptions

Apply the rank argument to new scores before considering violations of exchangeability.

#### 6.1 Adaptive prediction sets

Construct adaptive prediction sets from ordered class probabilities and a stated tie policy.

#### 6.2 Conformalized quantile regression

Compare fitted conditional quantiles with conformalized endpoints.

#### 6.3 Conformal prediction under covariate shift

Identify which target population and weighting assumptions support a coverage claim.

**Derivations and proof goals.** Derive a cumulative class-mass score for adaptive sets and the two-sided residual correction for quantile regression. Identify the broken symmetry under covariate shift and state when a weighted correction is justified.

**Planned worked example.** Compare sets for concentrated and diffuse forecasts. Apply one common correction to two unequal-width intervals.

**Independent exercise.** Describe a shift that preserves the outcome law given input but changes the score distribution. Separate empirical coverage from a theorem under shift.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Three rate intervals

**After chapter 01.** Implement the Wald, Wilson and Clopper–Pearson procedures at a shared confidence level. Include zero and all successes.

**Verification.** Compare Wilson and exact limits with SciPy binomial intervals and the Wald calculation with a normal reference using the same clipping convention. Check boundary behavior explicitly.

### P2 Resampling units

**After chapter 02.** Form a seeded percentile interval by resampling prompts, then compare row resampling on the same repeated measurements.

**Verification.** Compare against SciPy bootstrap with a matched method and sampling unit. Check a tiny case against the exact resample distribution. State a Monte Carlo tolerance and handle a constant sample.

### P3 Temperature study

**After chapter 04.** Fit a positive temperature on separate data. Compare held-out reliability before and after with matching bins and record sample counts.

**Verification.** Verify unchanged class order, probability sums and a temperature of one. Compare bin rates against a library with the same boundaries. Do not require test improvement.

### P4 Split conformal coverage

**After chapter 06.** Compute scores on fresh calibration examples after fixing the predictor. Record empirical coverage and mean set size against the target over repeated trials. Repeat under the shift discussed in chapter 6.

**Verification.** Check order statistics against sorted NumPy scores with the finite-sample index, ties and an infinite cutoff when necessary. Compare repeated coverage with sampling uncertainty rather than insisting every split reach the target.

## Visualization plan

**Static.** Plot reliability diagrams before and after temperature scaling using the same bin boundaries and evaluation cases. Show bin counts. Compare coverage and set size across controlled shifts with the rule fixed.

Interactive bin selector after chapter 3. Keep forecasts and observations fixed while changing bin edges. Display counts and error together so a lower binned error cannot be mistaken for a better predictor.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

When several judgments share a prompt, what does resampling individual judgments miss? Explain the limits of marginal coverage for a safety subgroup.

## Mastery assessment

Calculate a bootstrap standard error, expected calibration error and one prediction set. Explain the difference between a parameter interval and prediction coverage. Submit an uncertainty report with assumptions.

**Transfer check.** Given a rate, probabilities and prediction sets, identify three different targets of uncertainty. Reconstruct one interval and one cutoff, audit data reuse and explain whether any subgroup guarantee follows.

## Handoff

Use the identified sources of variation and uncertainty estimates to plan comparisons and validate measurement procedures.

Previous · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md) · Next · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md)

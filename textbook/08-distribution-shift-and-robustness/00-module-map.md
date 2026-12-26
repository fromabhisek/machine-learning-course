# Module 8 — Distribution Shift and Robustness

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-08) · [Progress](../../progress.md)

**Part III · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Assess which performance claims survive distribution changes and identify when weighting or robustness measures are credible.
- Classify observed shift evidence and defend or reject a weighting correction.
- Measure robustness within a declared input set and separate average from subgroup performance.

## Prerequisites and dependencies

01 — Work with expectations and constrained objectives. 04–05 — Measure performance and uncertainty. 07 — Distinguish changed inputs from changed mechanisms.

Use the linear score from Module 03. Revisit the covariate-shift example from Module 05 for target risk. Introduce disagreement and the domain divergence locally without assuming Module 14.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 04](../04-performance-estimation-and-metrics/00-module-map.md) · [Module 05](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · [Module 07](../07-causal-inference-and-mediation/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Which distribution changed? | Entry skills | P1 |
| 02 · Correcting the sampling distribution | 01 | P2 |
| 03 · Transfer and detection | 01, 02 | — |
| 04 · Worst-case objectives | 01 | — |
| 05 · Bounded input changes and training-data failures | 04 | P3 |

### 01 · Which distribution changed?

Separate the source used to fit a model from the population on which it will be assessed.

#### 1.1 Covariate shift and label shift

Compare covariate and label shift by naming each invariant conditional.

#### 1.2 Concept drift

Diagnose concept drift when the outcome mechanism changes.

**Derivations and proof goals.** Factor the joint law in both orders. Derive the target error as a weighted sum of conditional errors and show why a changed marginal alone cannot diagnose the mechanism.

**Planned worked example.** Reweight a two-group table with fixed conditional errors. Contrast a second table whose class-conditional inputs stay fixed.

**Independent exercise.** Design a check for each shift model and give an ambiguity that unlabelled target inputs cannot resolve.

### 02 · Correcting the sampling distribution

Establish transport assumptions before fitting weights.

#### 2.1 Importance weighting and the variance of weighted estimators

Derive importance weighting and quantify the variance penalty of large weights.

#### 2.2 Density-ratio estimation

Estimate target-to-source density ratios and examine the effect of class priors in a domain classifier.

**Derivations and proof goals.** Prove the change-of-measure identity under overlap and conditional invariance. Derive the second moment of the weighted loss and the source-versus-target odds formula including sampling priors.

**Planned worked example.** Calculate a weighted mean from two strata and change one rare stratum's mass. Compare the variance with a direct target estimate.

**Independent exercise.** Construct a support gap and a case where clipping reduces variance at the cost of bias. Diagnose a reversed density ratio.

### 03 · Transfer and detection

Distinguish predicting target error from detecting unusual examples.

#### 3.1 Domain adaptation and the divergence-based bound

Interpret each term and the assumptions of a divergence-based transfer bound.

#### 3.2 Out-of-distribution detection

Separate the detection score, threshold and consequences of false alarms.

#### 3.3 Spurious correlation and shortcut learning

Diagnose dependence on a spurious cue by changing that cue independently of the label.

**Derivations and proof goals.** Derive the binary domain adaptation bound through disagreement with a shared comparator. Identify source error, half the symmetric-difference divergence and the joint optimal error. Construct identical marginals with incompatible labels.

**Planned worked example.** Compare domains where a formatting cue predicts the source label and then reverses. Evaluate an out-of-distribution score under both changes.

**Independent exercise.** Explain why a small divergence or accurate domain detector alone fails to guarantee target success. Design a shortcut control.

### 04 · Worst-case objectives

Define what may vary before optimizing for robustness.

#### 4.1 Distributionally robust optimization

Specify the distribution set and the order of optimization in distributionally robust optimization.

#### 4.2 Group distributional robustness

Interpret group robustness as protection against changes in group proportions.

**Derivations and proof goals.** Write expected risk under an uncertainty set and prove that maximizing over all group mixtures selects the largest group loss. Contrast average and worst-group optima.

**Planned worked example.** Compare two classifiers on groups with unequal prevalence. Vary only the mixing weights.

**Independent exercise.** Give a case where aggregate accuracy improves while the worst group deteriorates. Challenge the completeness of the chosen group definition.

### 05 · Bounded input changes and training-data failures

Separate changes at evaluation time from corrupted training evidence.

#### 5.1 Adversarial perturbation as constrained optimization

Frame a permitted input change as constrained optimization with explicit units.

#### 5.2 Robust risk and the accuracy–robustness trade-off

Interpret robust risk, nominal accuracy and the accuracy–robustness trade-off.

#### 5.3 Data poisoning and backdoor attacks

Distinguish poisoning from trigger-dependent backdoor behavior using detection evidence and evaluation limits.

**Derivations and proof goals.** For a toy linear score derive its maximum change under a coordinatewise bound using the sum of absolute weights. Prove monotonicity of exact robust risk for nested sets and distinguish it from measured attack error.

**Planned worked example.** Compute a two-feature margin and certify whether every allowed perturbation preserves the label. Contrast this with a training-set anomaly.

**Independent exercise.** Compare two clean and robust accuracy pairs. Explain why failing to find a harmful perturbation does not certify robustness. Classify training-data risks from supplied incident descriptions.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Shifted evaluation

**After chapter 01.** Train a linear classifier on a controlled source population and freeze it. Evaluate fresh source and shifted target observations, retaining group membership.

**Verification.** Check against scikit-learn accuracy and a no-shift control with repeated sampling. Keep training and target identifiers separate.

### P2 Weighting correction

**After chapter 02.** Compare raw source error, importance-weighted source error and directly measured target error. Hold the trained model fixed. Vary overlap on purpose.

**Verification.** Compare the weighted calculation with the appropriate NumPy sum or normalized average. Recover unit weights at identical distributions. Flag absent support and report dispersion across draws.

### P3 Bounded accuracy loss

**After chapter 05.** Use synthetic numeric features and a specified linear classifier. Evaluate the same cases before and after an L∞-bounded change. Record the radius, coordinate scale and accuracy difference in percentage points.

**Verification.** Assert every coordinate bound and zero-radius identity. Compare the toy worst-case margin with the analytic bound and both accuracies with scikit-learn. State the tie policy.

## Visualization plan

**Static.** Compare source and target support, then plot error against perturbation radius with the predictor and input scale fixed.

Interactive mixture control after chapter 4. Hold group losses and model fixed. Move group prevalence and compare average loss with worst-group loss. Preserve a static table for the endpoint populations.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Which safety score changes come from a different mix of prompts, and which suggest different conditional behavior?

## Mastery assessment

Classify a shift from probability tables, derive a weighted estimate and construct a case where correction fails. Deliver a robustness report with assumptions and failure slices.

**Transfer check.** Audit an unfamiliar deployment change. Explain the support condition, diagnose unstable weights and report the bounded accuracy comparison with its exact input units. State what neither measurement establishes about untested changes.

## Handoff

Carry the bounded-change question into the geometry of margins. Keep distributional robustness distinct from a classifier's geometric margin.

Previous · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md) · Next · [Kernel Methods and Support Vector Machines](../09-kernel-methods-and-svm/00-module-map.md)

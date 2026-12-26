# Module 6 — Experimental Design and Measurement Validity

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-06) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Reproduce a comparison and account for multiple tests, ordering and label disagreement.
- Turn a claim into a pre-specified, reproducible matched comparison.
- Distinguish statistical evidence, human agreement and validity of an automated measure.

## Prerequisites and dependencies

04 — Choose metrics and uncontaminated comparisons. 05 — Identify independent units and quantify uncertainty.

Use the sampling model from Module 01. Fix the design before interpreting variation. The reproducibility chapter ties the earlier decisions together, so start the run log before any comparisons.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 04](../04-performance-estimation-and-metrics/00-module-map.md) · [Module 05](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · From a claim to a design | Entry skills | P1 |
| 02 · Can the measurement support the claim? | 01 | — |
| 03 · Agreement and external validation | 02 | P3 |
| 04 · Paired evidence and power | 01, 03 | P2 |
| 05 · Multiplicity and reproducibility | 01, 04 | — |

### 01 · From a claim to a design

Decide what evidence could contradict the claim before collecting outcomes.

#### 1.1 Hypothesis formulation and falsifiability

Define the population, comparison and outcome that would count against the hypothesis.

#### 1.2 Baselines and equal tuning effort

Hold search budgets and access to development data comparable.

#### 1.3 Ablation design

Isolate one change and distinguish a component effect from an interaction.

#### 1.4 Pre-specifying the analysis

Pre-specify the contrast, analysis and treatment of missing cases.

**Derivations and proof goals.** Define the target contrast and sampling unit. Derive how a change in both the method and tuning budget confounds the observed difference using an intermediate matched-budget comparison.

**Planned worked example.** Turn a claim about reasoning accuracy into a comparison on fixed prompt families with one ablated component.

**Independent exercise.** Find two hidden differences in a baseline comparison. Write a falsifiable claim, exclusion rule, tuning budget and primary endpoint before results.

### 02 · Can the measurement support the claim?

Check the intended construct before interpreting a precise difference.

#### 2.1 Construct validity, namely whether the metric measures the claim

Match the claimed capability with observable evidence.

#### 2.2 Label noise

Separate systematic and random label errors.

#### 2.3 Annotation protocols

Specify instructions, units, ambiguous labels and adjudication.

**Derivations and proof goals.** Express a measured positive rate in terms of prevalence and conditional error rates. Derive the resulting bias and construct a reversal when error rates differ between systems.

**Planned worked example.** Apply two annotation rubrics to four borderline answers. Separate rubric ambiguity from an accidental recording error.

**Independent exercise.** Propose an annotation protocol with independent judgments and adjudication. Give a case where perfect agreement measures the wrong property.

### 03 · Agreement and external validation

Once labels have a clear meaning, measure reproducibility and agreement with independent evidence.

#### 3.1 Inter-rater agreement and Cohen's kappa

Match two annotators by item and compute Cohen's kappa.

#### 3.2 Fleiss' kappa

Aggregate multiple ratings per item for Fleiss' kappa and check the design assumptions.

#### 3.3 Validating an automated judge against human labels

Evaluate an automated judge on independently held-out human labels and inspect disagreement by subgroup.

**Derivations and proof goals.** Derive chance agreement from marginals for Cohen’s kappa and from rating counts for Fleiss’ kappa. Show when the normalization is undefined. Contrast agreement with criterion validity.

**Planned worked example.** Use two raters on six items, then three raters with fixed item counts. Compute observed agreement and its chance baseline in each design.

**Independent exercise.** Construct a highly imbalanced rating table with high agreement and low kappa. Audit false approvals and false rejections on human-reviewed items.

### 04 · Paired evidence and power

Preserve the pairing induced by evaluating systems on shared items.

#### 4.1 Paired comparison and paired significance tests

Define matched cases and choose the null hypothesis and paired test together.

#### 4.2 Effect size and statistical power

Report effect units and distinguish statistical significance from sensitivity to an effect.

**Derivations and proof goals.** Derive the variance of a paired mean including the covariance term. Prove validity of an exact paired swap test under within-pair exchangeability. Relate effect magnitude, sample size and variance to power under stated assumptions.

**Planned worked example.** Enumerate swaps for three pairs. Contrast the sign of the estimated effect with evidence against the null.

**Independent exercise.** Explain why zero mean alone does not justify swaps. Plan sample size for a meaningful effect and predict what duplicated prompts would do to apparent power.

### 05 · Multiplicity and reproducibility

Interpret a family of comparisons only after defining its members and shared randomness.

#### 5.1 Multiple comparisons and false discovery rate

Distinguish expected false discovery proportion from the probability of any false rejection.

#### 5.2 Seed and ordering effects

Cross seeds and ordering deliberately and preserve case identifiers.

#### 5.3 Reproducibility, configuration logging and environment capture

Capture software versions, configurations, randomization and results for replay.

**Derivations and proof goals.** Derive the chance of at least one false positive for independent null tests. Define false discovery rate, trace the ordered step-up rule and justify its bound under independent valid null p-values.

**Planned worked example.** Apply a fixed false discovery rate target to five ordered p-values and compare the decisions with isolated tests.

**Independent exercise.** Reconstruct a contrast from a run manifest. Identify when unrecorded ordering or selective reporting would prevent reproduction.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Replayable experiment

**After chapter 01.** Start the harness with run and item identifiers, a seed and ordering schedule, configurations, environment versions and raw and summarized outcomes. Use it for P2 and P3, then audit replay after chapter 05.

**Verification.** Replay one run, compare persisted and recomputed summaries with NumPy and reject missing or duplicate identifiers. Document which outputs should be identical and which may vary.

### P2 Matched significance test

**After chapter 04.** Implement a paired randomization test under exchangeability. Preserve pair identifiers and record the alternative, statistic and resampling rule.

**Verification.** Compare a tiny exact distribution with SciPy paired permutation testing under the same tail convention. Check label swaps, all ties and a simulated null. Report effect size alongside significance.

### P3 Agreement audit

**After chapter 03.** Align two annotation files by item identifier, calculate observed and chance agreement and compute Cohen's kappa.

**Verification.** Compare with scikit-learn on identical class labels. Permute row order without changing item identities, handle zero denominator and distinguish missing from negative labels.

## Visualization plan

**Static.** Use paired differences to reveal variation hidden by aggregate means. Plot simulated power against sample size at fixed effect and decision rule.

A static annotation table links each judgment to a shared item. Keep the item set fixed when comparing observed and chance agreement. A moving diagram adds no information here.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Can two judges agree while both miss a class of unsafe responses? Specify a reviewed comparison that could detect this failure.

## Mastery assessment

Write a preregistration, justify an ablation, compute agreement from counts and interpret adjusted decisions. Deliver the harness, run record and judge audit.

**Transfer check.** Review a new study plan before seeing results. Detect a tuning asymmetry, identify the independent unit and multiplicity family, and specify which validation failure would invalidate the claim regardless of significance.

## Handoff

Carry a precisely defined comparison into causal analysis and ask which assumptions would turn an observed contrast into an intervention effect.

Previous · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · Next · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md)

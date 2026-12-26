# Module 6 — Experimental Design and Measurement Validity

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-06) · [Progress](../../progress.md)

**Part II · Deep** · 4 hours in the original plan · Provisional

## Objective

Design a reproducible comparison that separates uncertainty in a model effect from error in the instrument used to measure it.

## Prerequisites and earlier modules

04 — Choose metrics and uncontaminated comparisons. 05 — Identify independent units and quantify uncertainty.

## Provisional chapter sequence

### 01 Before observing outcomes

Specify what would falsify the hypothesis, allocate equal tuning effort and commit to the comparison before seeing results.

**Scope** — Hypothesis formulation and falsifiability; baselines and equal tuning effort; ablation design; pre-specifying the analysis.

### 02 Paired comparisons

Match observations, estimate effect size, choose paired tests and reason about power.

**Scope** — paired comparison and paired significance tests; effect size and statistical power.

### 03 Families of claims

Examine multiple comparisons and false discovery rate (FDR) control.

**Scope** — multiple comparisons and false discovery rate.

### 04 Measurement validity

Check whether the metric measures the intended construct. Contrast agreement between annotators with automated judge accuracy against human labels.

**Scope** — Construct validity, namely whether the metric measures the claim; label noise; annotation protocols; inter-rater agreement, Cohen's kappa and Fleiss' kappa; validating an automated judge against human labels.

### 05 Reproducibility

Replay a comparison from its environment, configuration and results. Vary seeds and ordering separately.

**Scope** — seed and ordering effects; reproducibility, configuration logging and environment capture.

## Practice and verification

- **P1** — An experiment harness with seed control, configuration logging and result capture.
- **P2** — a paired significance test between two systems.
- **P3** — Cohen's kappa computed from two annotators' labels on the same items.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Run two systems on matched items. Save seeds, configuration, environment and outcomes through the harness. Test paired differences and compute Cohen's kappa on the two annotators’ shared items.
- **Checks** — Reject duplicate or unmatched pairs. Compare the test and agreement calculations with trusted implementations and handle undefined kappa. Replay a seeded run and compare summaries.
- **Visual plan** — Use paired differences to reveal variation hidden by aggregate means. Plot simulated power against sample size at fixed effect and decision rule.

## Exercises and deliverables

Write a preregistration, justify an ablation, compute agreement from counts and interpret adjusted decisions. Deliver the harness, run record and judge audit.

## Research connection

Can two judges agree while both miss a class of unsafe responses? Specify a reviewed comparison that could detect this failure.

## Handoff

Carry a precisely defined comparison into causal analysis and ask which assumptions would turn an observed contrast into an intervention effect.

Previous · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · Next · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md)

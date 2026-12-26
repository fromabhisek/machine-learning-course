# Module 6 — Experimental Design and Measurement Validity

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part II · Deep** · Planning map

## Objective

Design a reproducible comparison that separates uncertainty in a model effect from error in the instrument used to measure it.

## Prerequisites and earlier modules

04 — Choose metrics and uncontaminated comparisons. 05 — Identify independent units and quantify uncertainty.

## Syllabus coverage

**Topics** — hypotheses, baselines, ablations, paired tests, effect size, power, multiple comparisons, FDR, preregistration, annotation, kappa, judge validation and reproducibility.

**Required practical work** — experiment harness, paired test and Cohen's kappa.

## Provisional chapter sequence

1. **Before observing outcomes** — Define hypotheses, baselines, ablations and a preregistration plan.
2. **Paired comparisons** — Match observations, estimate effect size, choose paired tests and reason about power.
3. **Families of claims** — Examine multiple comparisons and false discovery rate (FDR) control.
4. **Measurement validity** — Specify annotation rules, calculate agreement with kappa and validate a judge against reviewed labels.
5. **Reproducibility** — Reconstruct the contrast from recorded inputs, configuration and results.

## Practice and verification

- **Implementation and experiment** — Build an experiment harness with paired case identifiers and run metadata. Use a notebook to implement a paired test and Cohen's kappa. Simulate a known effect and vary the sample size and judge error.
- **Checks** — Reject duplicate or unmatched pairs. Compare the test and agreement calculations with trusted implementations and handle undefined kappa. Replay a seeded run and compare summaries.
- **Visual plan** — Use paired differences to reveal variation hidden by aggregate means. Plot simulated power against sample size at fixed effect and decision rule.

## Exercises and deliverables

Write a preregistration, justify an ablation, compute agreement from counts and interpret adjusted decisions. Deliver the harness, run record and judge audit.

## Research connection

Can two judges agree while both miss a class of unsafe responses? Specify a reviewed comparison that could detect this failure.

## Handoff

Carry a precisely defined comparison into causal analysis and ask which assumptions would turn an observed contrast into an intervention effect.

Previous · [Uncertainty, Calibration and Conformal Prediction](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · Next · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md)

# Module 8 — Distribution Shift and Robustness

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-08) · [Progress](../../progress.md)

**Part III · Deep** · 4 hours in the original plan · Provisional

## Objective

Assess which performance claims survive distribution changes and identify when weighting or robustness measures are credible.

## Prerequisites and earlier modules

01 — Work with expectations and constrained objectives. 04–05 — Measure performance and uncertainty. 07 — Distinguish changed inputs from changed mechanisms.

## Provisional chapter sequence

### 01 Types of change

Separate covariate shift, label shift and concept drift by specifying which distributions remain fixed.

**Scope** — Covariate shift, label shift and concept drift.

### 02 Correcting a mismatch

Estimate density ratios, assess overlap and trace how large weights change variance. Interpret the divergence term and remaining error terms in a domain adaptation bound.

**Scope** — importance weighting and the variance of weighted estimators; density-ratio estimation; domain adaptation and the divergence-based bound.

### 03 Detecting failures

Evaluate out-of-distribution (OOD) detection and shortcut reliance.

**Scope** — out-of-distribution detection; spurious correlation and shortcut learning.

### 04 Robust objectives

Compare worst-group and distributional objectives with a constrained perturbation of individual inputs. Measure clean and robust accuracy separately.

**Scope** — distributionally robust optimization; group distributional robustness; adversarial perturbation as constrained optimization; robust risk and the accuracy–robustness trade-off.

### 05 Training-data risks

Distinguish poisoning and backdoors from naturally occurring shifts and explain the limits of evaluation evidence.

**Scope** — data poisoning and backdoor attacks.

## Practice and verification

- **P1** — Training under one distribution and evaluating under a shifted one.
- **P2** — correction by importance weighting.
- **P3** — an L∞-bounded perturbation of a linear classifier with the resulting accuracy drop measured.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Train on the source and evaluate on a shifted target. Compare importance-weighted source risk with measured target risk. For a toy linear classifier enforce the L∞ bound on every input change and report clean accuracy minus perturbed accuracy.
- **Checks** — Verify unit weights for identical distributions, flag unsupported target regions and check perturbation bounds and the zero-radius case.
- **Visual plan** — Compare source and target support, then plot error against perturbation radius with the predictor and input scale fixed.

## Exercises and deliverables

Classify a shift from probability tables, derive a weighted estimate and construct a case where correction fails. Deliver a robustness report with assumptions and failure slices.

## Research connection

Which safety score changes come from a different mix of prompts, and which suggest different conditional behavior?

## Handoff

Carry the bounded-change question into the geometry of margins. Keep distributional robustness distinct from a classifier's geometric margin.

Previous · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md) · Next · [Kernel Methods and Support Vector Machines](../09-kernel-methods-and-svm/00-module-map.md)

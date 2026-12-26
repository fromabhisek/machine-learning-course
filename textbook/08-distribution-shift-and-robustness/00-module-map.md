# Module 8 — Distribution Shift and Robustness

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part III · Deep** · Planning map

## Objective

Assess which performance claims survive distribution changes and identify when weighting or robustness measures are credible.

## Prerequisites and earlier modules

01 — Work with expectations and constrained objectives. 04–05 — Measure performance and uncertainty. 07 — Distinguish changed inputs from changed mechanisms.

## Syllabus coverage

**Topics** — covariate/label shift, concept drift, importance weighting, density ratios, domain adaptation, OOD detection, shortcuts, DRO, adversarial perturbation, robust risk, poisoning and backdoors.

**Required practical work** — shifted evaluation, weighting correction and bounded perturbation.

## Provisional chapter sequence

1. **Types of change** — Separate covariate shift, label shift and concept drift by specifying which distributions remain fixed.
2. **Correcting a mismatch** — Derive importance weighting from density ratios, examine support and relate the result to domain adaptation.
3. **Detecting failures** — Evaluate out-of-distribution (OOD) detection and shortcut reliance.
4. **Robust objectives** — Contrast bounded adversarial perturbation, robust risk and distributionally robust optimization (DRO).
5. **Training-data risks** — Distinguish poisoning and backdoors from naturally occurring shifts and explain the limits of evaluation evidence.

## Practice and verification

- **Implementation and experiment** — In a notebook evaluate a fixed predictor on controlled source and target samples. Implement weighting correction and a bounded perturbation test on toy inputs. Compare estimated target risk with directly measured target risk.
- **Checks** — Verify unit weights for identical distributions, flag unsupported target regions and check perturbation bounds and the zero-radius case.
- **Visual plan** — Compare source and target support, then plot error against perturbation radius with the predictor and input scale fixed.

## Exercises and deliverables

Classify a shift from probability tables, derive a weighted estimate and construct a case where correction fails. Deliver a robustness report with assumptions and failure slices.

## Research connection

Which safety score changes come from a different mix of prompts, and which suggest different conditional behavior?

## Handoff

Carry the bounded-change question into the geometry of margins. Keep distributional robustness distinct from a classifier's geometric margin.

Previous · [Causal Inference and Mediation](../07-causal-inference-and-mediation/00-module-map.md) · Next · [Kernel Methods and SVM](../09-kernel-methods-and-svm/00-module-map.md)

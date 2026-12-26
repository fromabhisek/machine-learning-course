# Module 7 — Causal Inference and Mediation

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part III · Deep** · Planning map

## Objective

Decide whether an intervention or mediated effect can be identified from a proposed causal model and available observations.

## Prerequisites and earlier modules

01 — Condition and average over distributions. 06 — Define a contrast, population and measurement process before interpreting effects.

## Syllabus coverage

**Topics** — SCMs, DAGs, interventions, do-operator, confounding, backdoor/frontdoor, d-separation, colliders, Simpson's paradox, mediation, instruments, propensity scores and causal-discovery limits.

**Required practical work** — confounding, collider and mediation simulations.

## Provisional chapter sequence

1. **Causal models** — Translate structural causal models (SCMs) into directed acyclic graphs (DAGs). Distinguish conditioning from interventions using the do-operator.
2. **Paths and selection** — Use d-separation to reason about confounding, colliders and Simpson's paradox.
3. **Identification** — State and check the assumptions behind backdoor and frontdoor adjustment.
4. **Alternative strategies** — Evaluate instruments and propensity scores, including overlap and unmeasured causes.
5. **Mediation and limits** — Separate direct and indirect paths, state identifying assumptions and explain causal-discovery limits.

## Practice and verification

- **Implementation and experiment** — In one simulation notebook generate a confounded comparison, a collider selection example and a mediation process. Implement interventions by replacing the relevant structural equation. Contrast observed, adjusted and simulated intervention effects.
- **Checks** — Compare with exact small probability tables or known generating effects. Check that intervening removes dependence on the original assignment rule. Vary a violated assumption separately.
- **Visual plan** — Draw each causal graph beside its intervention graph. Mark which arrows disappear and which paths conditioning opens or blocks.

## Exercises and deliverables

Trace paths, derive an adjustment formula and reject an invalid instrument. Submit a simulation report distinguishing known generating truth from claims available from observations.

## Research connection

Does conditioning on accepted model answers change the apparent effect of a prompt? Explain when a reasoning trace could be a mediator and what remains unverified.

## Handoff

Use the assumptions about mechanisms and selection to identify what might change between training and deployment.

Previous · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md) · Next · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md)

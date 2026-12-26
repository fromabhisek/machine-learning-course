# Module 7 — Causal Inference and Mediation

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-07) · [Progress](../../progress.md)

**Part III · Deep** · 4 hours in the original plan · Provisional

## Objective

Decide whether an intervention or mediated effect can be identified from a proposed causal model and available observations.

## Prerequisites and earlier modules

01 — Condition and average over distributions. 06 — Define a contrast, population and measurement process before interpreting effects.

## Provisional chapter sequence

### 01 Causal models

Compare observations, controlled randomization and individual counterfactuals using structural equations and directed acyclic graphs.

**Scope** — Association, intervention and counterfactual; structural causal models; graphs, interventions and the do-operator; randomized and controlled intervention.

### 02 Paths and selection

Use d-separation to evaluate a proposed adjustment set and show how conditioning on selection can open a path.

**Scope** — confounding; colliders and selection bias; Simpson's paradox.

### 03 Identification

Apply the backdoor and frontdoor criteria to derive adjustment formulas under their respective assumptions.

**Scope** — the backdoor and frontdoor criteria; adjustment formulas; d-separation as a tool for choosing an adjustment set.

### 04 Alternative strategies

Compare instrumental variables with propensity score matching. Check assumptions and overlap before interpreting either.

**Scope** — instrumental variables; propensity scores and matching.

### 05 Mediation and limits

Decompose a total effect on a stated scale and explain why observational structure alone may not identify the paths.

**Scope** — mediation analysis; direct, indirect and total effects; limits of causal discovery from observational data.

## Practice and verification

- **P1** — A simulated confounded dataset in which naive regression recovers the wrong effect and backdoor adjustment recovers the correct one.
- **P2** — a collider simulation showing dependence induced by conditioning.
- **P3** — a mediation simulation separating direct from indirect effect.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Simulate a known effect. Show how naive regression misses it and how backdoor adjustment recovers it within sampling uncertainty. Test for dependence before and after conditioning on a collider. In a separate mediation model estimate direct and indirect effects and check their sum on an additive scale.
- **Checks** — Compare with exact small probability tables or known generating effects. Check that intervening removes dependence on the original assignment rule. Vary a violated assumption separately.
- **Visual plan** — Draw each causal graph beside its intervention graph. Mark which arrows disappear and which paths conditioning opens or blocks.

## Exercises and deliverables

Trace paths, derive an adjustment formula and reject an invalid instrument. Submit a simulation report distinguishing known generating truth from claims available from observations.

## Research connection

Does conditioning on accepted model answers change the apparent effect of a prompt? Explain when a reasoning trace could be a mediator and what remains unverified.

## Handoff

Use the assumptions about mechanisms and selection to identify what might change between training and deployment.

Previous · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md) · Next · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md)

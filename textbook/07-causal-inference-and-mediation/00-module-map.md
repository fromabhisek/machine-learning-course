# Module 7 — Causal Inference and Mediation

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-07) · [Progress](../../progress.md)

**Part III · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Decide whether an intervention or mediated effect can be identified from a proposed causal model and available observations.
- Choose and defend an identification strategy or state why the effect is unidentified.
- Validate an estimate against known interventions while separating statistical error from identifying assumptions.

## Prerequisites and dependencies

01 — Condition and average over distributions. 06 — Define a contrast, population and measurement process before interpreting effects.

Use the regression fit from Module 03 as a descriptive starting point. Introduce directed paths and separation here. The later graphical-model survey is unnecessary for this argument.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 06](../06-experimental-design-and-measurement-validity/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Three causal questions | Entry skills | — |
| 02 · Open and closed paths | 01 | P2 |
| 03 · Identification by design and adjustment | 02 | P1 |
| 04 · Matching and instruments | 03 | — |
| 05 · Mediation and limits | 01, 03 | P3 |

### 01 · Three causal questions

Define the data-generating process before deciding what the data identify.

#### 1.1 Structural causal models

Specify structural assignments, external causes and a directed acyclic graph.

#### 1.2 Graphs, interventions and the do-operator

Connect graph surgery to the do-operator and the truncated factorization.

#### 1.3 Association, intervention and counterfactual

Distinguish observation, intervention and a hypothetical alternative for a specific unit.

**Derivations and proof goals.** Construct a structural causal model from equations and external inputs. Derive intervention distributions by replacing an equation. Contrast population intervention averages with counterfactuals using the same external inputs.

**Planned worked example.** Use a two-variable model where observing treatment also changes what is known about its cause. Compare conditioning, assignment and an individual counterfactual.

**Independent exercise.** Create two explanations with the same observed association and different intervention effects. State which additional evidence could distinguish them.

### 02 · Open and closed paths

Learn which associations adjustment creates or removes before using formulas.

#### 2.1 Confounding

Identify a common cause and the open path it creates.

#### 2.2 Colliders and selection bias

Trace collider conditioning and selection into the sample.

#### 2.3 d-separation as a tool for choosing an adjustment set

Define active paths and d-separation. Use them in the appropriate modified graph to test a proposed adjustment set.

#### 2.4 Simpson's paradox

Compare within-stratum and aggregate contrasts before deciding which causal question is meaningful.

**Derivations and proof goals.** Derive conditional independences in a chain, fork and collider by factorization. Demonstrate selection-induced dependence in a binary table. Apply the d-separation criterion including descendants of colliders.

**Planned worked example.** Compute two stratum-specific rates and a reversed pooled association. Trace the weights that produce Simpson's paradox.

**Independent exercise.** Mark every path in a new graph and predict the effect of conditioning on a common effect or its descendant. Distinguish confounding from selection.

### 03 · Identification by design and adjustment

Connect blocked paths and experimental assignment to estimable quantities.

#### 3.1 Randomized and controlled intervention

Explain what random assignment changes and what noncompliance or attrition can still disrupt.

#### 3.2 Backdoor and frontdoor criteria

Check the backdoor and frontdoor criteria separately on proposed graphs.

#### 3.3 Adjustment formulas

Translate a valid adjustment set or mediator strategy into weighted observable quantities.

**Derivations and proof goals.** Prove the backdoor formula under consistency, conditional exchangeability and positivity. Derive frontdoor identification by combining the identified treatment-to-mediator and mediator-to-outcome effects under its graph conditions.

**Planned worked example.** Use a binary confounder to standardize both arms to one population. Walk through a separate frontdoor graph with hidden treatment–outcome confounding.

**Independent exercise.** Remove one frontdoor condition and isolate the invalid step. Contrast an observational comparison with a randomized controlled intervention.

### 04 · Matching and instruments

Choose assumptions for cases where a simple adjustment argument is difficult.

#### 4.1 Propensity scores and matching

Compare covariate balance before and after propensity score matching.

#### 4.2 Instrumental variables

Assess instrument assumptions and distinguish a local effect from a population effect.

**Derivations and proof goals.** Prove the balancing property for a true propensity score. Derive the binary instrumental-variable ratio under relevance, independence, exclusion and monotonicity and state whose effect it identifies.

**Planned worked example.** Match treated units to controls by score and inspect unmatched extremes. Compute a ratio from outcome and treatment contrasts by instrument.

**Independent exercise.** Reject a proposed instrument with a direct path to the outcome. Diagnose lack of common support and explain how discarding cases changes the target.

### 05 · Mediation and limits

Separate identifying an overall effect from explaining a pathway.

#### 5.1 Mediation analysis

Define a mediator and temporal order before interpreting a path.

#### 5.2 Direct, indirect and total effects

Distinguish controlled and natural contrasts and state the scale for the total effect.

#### 5.3 Limits of causal discovery from observational data

Explain why observational equivalence can leave causal direction unresolved.

**Derivations and proof goals.** Define direct and indirect effects using explicit mediator settings. Derive an additive decomposition by adding and subtracting one nested counterfactual. State the stronger assumptions for identification and the restrictions for a coefficient product.

**Planned worked example.** Trace a linear model without interactions. Compare the direct coefficient and mediated product with the total change under intervention.

**Independent exercise.** Add a hidden mediator–outcome cause. Show which interpretation fails even under randomized treatment. Give two graph orientations compatible with the same independences.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Backdoor recovery

**After chapter 03.** Simulate a shared cause of treatment and outcome with a known nonzero effect. Contrast naive regression, standardization over the common cause and a simulated intervention.

**Verification.** Compare regressions with scikit-learn and the adjusted mean with direct intervention over repeated draws. Set a tolerance using simulation error and report the expected bias of the naive estimate.

### P2 Collider selection

**After chapter 02.** Generate independent binary causes and a common effect. Measure association before and after conditioning on the effect.

**Verification.** Check the joint distribution against an enumerated table and NumPy counts. Verify induced dependence in the specified example and avoid interpreting finite-sample noise as confounding.

### P3 Mediated pathways

**After chapter 05.** Generate a linear additive treatment, mediator and outcome system. Compare controlled intervention contrasts, the product of path coefficients and the total effect.

**Verification.** Verify fitted paths against library regressions. Check the decomposition against generating parameters and Monte Carlo error. Introduce a mediator–outcome common cause and identify which estimate loses its interpretation.

## Visualization plan

**Static.** Draw each causal graph beside its intervention graph. Mark which arrows disappear and which paths conditioning opens or blocks.

Interactive conditioning toggle after chapter 2. Reuse the same simulated rows. Compare the joint counts before and after collider selection. Keep the causal arrows fixed so selection is distinct from intervention.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Does conditioning on accepted model answers change the apparent effect of a prompt? Explain when a reasoning trace could be a mediator and what remains unverified.

## Mastery assessment

Trace paths, derive an adjustment formula and reject an invalid instrument. Submit a simulation report distinguishing known generating truth from claims available from observations.

**Transfer check.** For a fresh causal graph, state the estimand and required assumptions. Defend an adjustment set or exhibit an open path. Explain why success under one simulation cannot prove identification in another system.

## Handoff

Use the assumptions about mechanisms and selection to identify what might change between training and deployment.

Previous · [Experimental Design and Measurement Validity](../06-experimental-design-and-measurement-validity/00-module-map.md) · Next · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md)

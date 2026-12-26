# Module 15 — Probabilistic Graphical Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part V · Recognize** · Planning map

## Objective

Recognize what a probabilistic graph encodes and choose the inference question that matches the desired output.

## Prerequisites and earlier modules

01 — Read joint and conditional probabilities. 07 — Recall directed graphs and separation. 11 — Recognize factors and hidden variables.

## Syllabus coverage

**Topics** — Bayesian networks, conditional independence, Markov blankets, MRFs, factor graphs, sum-product/max-sum and HMM forward–backward/Viterbi.

## Provisional chapter sequence

1. **Directed structure** — Interpret Bayesian networks, conditional independence and Markov blankets.
2. **Alternative representations** — Contrast Markov random fields (MRFs) with factor graphs.
3. **Messages** — Distinguish sum-product from max-sum by the quantity each seeks.
4. **Sequences** — Recognize hidden Markov model (HMM) forward–backward and Viterbi inference and their different outputs.

## Practice and verification

- **Implementation and experiment** — No implementation or notebook is required. Trace a tiny hidden-state sequence on paper and compare a state marginal with a most probable complete path.
- **Checks** — Check the trace against a supplied enumeration of paths. Verify that the cited independence follows from the graph and distinguish probabilistic from causal claims.
- **Visual plan** — Use a small labelled graph to show a Markov blanket and a short chain to show message direction. Hold the observations fixed while comparing the two questions.

## Exercises and deliverables

Identify a blanket, read a factorization and choose an inference method from a verbal question. Submit an annotated graph and a marginal-versus-path explanation.

## Research connection

What would a hidden-state interpretation of reasoning traces assume? Explain why an inferred state sequence alone cannot reveal the underlying mechanism.

## Handoff

Distinguish using graph structure to represent probability from propagating supervision over similar examples.

Previous · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md) · Next · [Learning Beyond Full Supervision](../16-learning-beyond-full-supervision/00-module-map.md)

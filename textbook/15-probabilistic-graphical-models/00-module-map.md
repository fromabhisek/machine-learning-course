# Module 15 — Probabilistic Graphical Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-15) · [Progress](../../progress.md)

**Part V · Recognize** · 2 hours in the original plan · Provisional

## Objective

Recognize what a probabilistic graph encodes and choose the inference question that matches the desired output.

## Prerequisites and earlier modules

01 — Read joint and conditional probabilities. 07 — Recall directed graphs and separation. 11 — Recognize factors and hidden variables.

## Provisional chapter sequence

### 01 Directed structure

Read each conditional factor from its parents and identify the variables in a Markov blanket.

**Scope** — Bayesian networks and factorization over parents; conditional independence; the Markov blanket.

### 02 Alternative representations

Compare directed factorization with clique potentials. Trace moralization before relating variables to factors.

**Scope** — Markov random fields, cliques and potential functions; moralization; factor graphs.

### 03 Messages

Distinguish sum-product from max-sum by the quantity each seeks.

**Scope** — the sum-product and max-sum algorithms in outline.

### 04 Sequences

Recognize hidden Markov model (HMM) forward–backward and Viterbi inference and their different outputs.

**Scope** — hidden Markov models, the forward–backward algorithm and the Viterbi algorithm.

## Practice and verification

**Practical status** — Optional, for course examination: the forward–backward and Viterbi algorithms for a small hidden Markov model, verified against brute-force enumeration.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply if code is written.

- **Study option** — Optional for a course examination only. Run forward–backward and Viterbi on a small hidden Markov model and compare with brute-force enumeration. No mandatory implementation or notebook.
- **Checks** — For the optional exercise, assert that posterior marginals and best-path probability agree with brute-force enumeration. Verify that the cited independence follows from the graph and distinguish probabilistic from causal claims.
- **Visual plan** — Use a small labelled graph to show a Markov blanket and a short chain to show message direction. Hold the observations fixed while comparing the two questions.

## Conceptual review

Identify a blanket, read a factorization and choose an inference method from a verbal question. Explain the difference between a marginal and a path in words.

## Research connection

What would a hidden-state interpretation of reasoning traces assume? Explain why an inferred state sequence alone cannot reveal the underlying mechanism.

## Handoff

Distinguish using graph structure to represent probability from propagating supervision over similar examples.

Previous · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md) · Next · [Learning Beyond Full Supervision](../16-learning-beyond-full-supervision/00-module-map.md)

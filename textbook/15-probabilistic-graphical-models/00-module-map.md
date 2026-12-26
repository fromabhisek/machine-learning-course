# Module 15 — Probabilistic Graphical Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-15) · [Progress](../../progress.md)

**Part V · Recognize** · 2 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Explain why a conditional independence statement alone cannot justify intervention.
- Read a factorization and identify the independence assumptions it asserts.
- Distinguish state marginals from a globally most probable sequence.

## Prerequisites and dependencies

01 — Read joint and conditional probabilities. 07 — Recall directed graphs and separation. 11 — Recognize factors and hidden variables.

Reuse separation from Module 07. Specify the distinction between a factorization and causal intervention before reading messages.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 07](../07-causal-inference-and-mediation/00-module-map.md) · [Module 11](../11-probabilistic-models-and-latent-variables/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Recognize**. Read the notation, identify assumptions and explain which idea applies. Use the cases as short oral or written checks with model answers. Formal proofs and derivations are outside the required assessment.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Reading a directed model | Entry skills | — |
| 02 · Undirected and factor representations | 01 | — |
| 03 · Two inference questions | 02 | — |
| 04 · Hidden sequences | 03 | P1 (optional) |

### 01 · Reading a directed model

Use conditional distributions from Module 01 and separation from Module 07 without assuming causal meaning.

#### 1.1 Bayesian networks and factorization over parents

Match Bayesian network arrows to the factors they specify.

#### 1.2 Conditional independence

Recognize conditional independence under a stated observation set.

#### 1.3 Markov blanket

Identify the Markov blanket of a queried node.

**Mathematical reading.** Read a joint probability as a product of parent-conditioned terms. No proof of a graphical equivalence theorem is required.

**Planned worked example.** Identify the parents, children and other parents of children for one node in a four-node graph.

**Independent exercise.** Find an independence implied by the graph and one dependence the graph permits without requiring.

### 02 · Undirected and factor representations

Separate the graph of variable relationships from the graph of terms in a product.

#### 2.1 Markov random fields, cliques and potential functions

Locate cliques and their potential functions in a Markov random field.

#### 2.2 Moralization

Recognize the parent connections and undirected edges introduced by moralization.

#### 2.3 Factor graphs

Distinguish variable nodes from factor nodes and identify their arguments.

**Mathematical reading.** Recognize nonnegative potentials and a global normalizer. Distinguish a factor from a conditional probability.

**Planned worked example.** Moralize a graph with two parents of one child, then match a supplied product to a factor graph.

**Independent exercise.** Point out where an arrow direction is lost and why the new edge is not evidence of a causal link.

### 03 · Two inference questions

Name the requested output before choosing a message rule.

#### 3.1 Sum-product and max-sum algorithms in outline

Identify the purposes of sum-product and max-sum on a tree in outline.

**Mathematical reading.** Distinguish summing products of probabilities from maximizing sums of log scores. Recognize why a maximizing assignment needs choices recorded along the way.

**Planned worked example.** Compare the sum of two path weights with the larger individual weight.

**Independent exercise.** Choose a message operation for a marginal query and for a best assignment. Explain why independent marginal choices can disagree with a joint optimum.

### 04 · Hidden sequences

Use a chain to connect message direction with the observations used.

#### 4.1 Hidden Markov models

Recognize the conditional independence assumptions of a hidden Markov model.

#### 4.2 Forward–backward and Viterbi algorithms

Distinguish forward–backward smoothing from Viterbi sequence decoding.

**Mathematical reading.** Identify transition and emission factors, forward and backward information and the role of a Viterbi backpointer. Algorithm derivations are optional.

**Planned worked example.** Given a table of complete path probabilities, identify a most probable path and a state marginal.

**Independent exercise.** Select an algorithm for a request about one time step versus the complete sequence and state what its output cannot establish.

## Practical work and verification

**Syllabus status.** Optional, for course examination: the forward–backward and Viterbi algorithms for a small hidden Markov model, verified against brute-force enumeration.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply to any optional code.

### P1 Optional examination exercise

**After chapter 04.** Only for examination preparation, run forward–backward and Viterbi on a tiny hidden Markov model with strictly positive evidence probability. Enumerate every hidden path independently.

**Verification.** Compare normalized state marginals and best-path probability with enumeration. Allow tied optima. If coded from scratch, also assert agreement with a matched reference library. No required notebook.

## Visualization plan

Static diagrams after chapters 1 and 2. Hold the variables fixed while changing the graph representation. For chapter 4 label message directions on one chain with the same evidence throughout.

## Research connection

What would a hidden-state interpretation of reasoning traces assume? Explain why an inferred state sequence alone cannot reveal the underlying mechanism.

## Mastery assessment

Identify a blanket, read a factorization and choose an inference method from a verbal question. Explain the difference between a marginal and a path in words.

**Transfer check.** Given a small unfamiliar graph, identify the conditioning set and the required query. Explain whether a marginal or a path is needed without implementing either algorithm.

## Handoff

Distinguish using graph structure to represent probability from propagating supervision over similar examples.

Previous · [Statistical Learning Theory](../14-statistical-learning-theory/00-module-map.md) · Next · [Learning Beyond Full Supervision](../16-learning-beyond-full-supervision/00-module-map.md)

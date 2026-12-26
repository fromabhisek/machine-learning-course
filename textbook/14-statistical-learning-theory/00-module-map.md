# Module 14 — Statistical Learning Theory

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-14) · [Progress](../../progress.md)

**Part V · Recognize** · 3 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Distinguish class-wide statements from guarantees about a margin or an algorithm.
- Recognize the assumptions behind a sample-size or generalization statement.
- Explain when a guarantee leaves an observed learning curve unresolved.

## Prerequisites and dependencies

02 — Recall empirical and population risk, capacity and double descent. 06 — Distinguish an observed result from a general claim. 09 — Interpret margins.

Treat the curves from Module 02 as observations to interpret. Do not repeat the resampling lab or require a new bound proof.

Review as needed · [Module 02](../02-generalization-and-model-fitting/00-module-map.md) · [Module 06](../06-experimental-design-and-measurement-validity/00-module-map.md) · [Module 09](../09-kernel-methods-and-svm/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Recognize**. Read the notation, identify assumptions and explain which idea applies. Use the cases as short oral or written checks with model answers. Formal proofs and derivations are outside the required assessment.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Reading a guarantee | Entry skills | — |
| 02 · Controlling a class | 01 | — |
| 03 · What the procedure contributes | 01, 02 | — |
| 04 · When a guarantee is inconclusive | 02, 03 | P1 (optional) |

### 01 · Reading a guarantee

Name the population, hypothesis class and source of probability first.

#### 1.1 Empirical and true risk

Distinguish empirical and true risk for a fixed rule.

#### 1.2 PAC and agnostic PAC learnability

Identify realizable and agnostic probably approximately correct (PAC) claims.

#### 1.3 Sample complexity

Interpret sample complexity as a dependence on the desired guarantee.

**Mathematical reading.** Read the roles of accuracy, confidence and sample size in a supplied guarantee. Identify whether the target is an absolute error or excess over a comparator.

**Planned worked example.** Contrast a noise-free classification task with one where no rule in the class is perfect.

**Independent exercise.** Identify the comparator in two paraphrased guarantees and mark a claim that silently changes the population.

### 02 · Controlling a class

A statement about a selected rule may need control over many possible rules.

#### 2.1 Uniform convergence

Recognize the simultaneous quantifier in uniform convergence.

#### 2.2 Shattering and VC dimension

Relate shattering to Vapnik–Chervonenkis dimension.

#### 2.3 Bias–complexity trade-off

Identify when restricting a class makes the best achievable approximation worse even if estimation becomes easier.

#### 2.4 Rademacher complexity

Interpret correlation with random labels as a measure of richness.

**Mathematical reading.** Read a supremum over a class as the largest discrepancy. Identify random signs in a displayed Rademacher average. Leave bound derivations to theory study beyond this module.

**Planned worked example.** Inspect all label assignments on two ordered points for one-sided threshold rules.

**Independent exercise.** Spot a missing labeling and explain why fitting one observed labeling does not establish shattering.

### 03 · What the procedure contributes

Distinguish properties of a class, the fitted solution and the learning rule.

#### 3.1 Margin-based bounds

Recognize a margin-based bound and its normalization assumptions.

#### 3.2 Algorithmic stability

Identify the perturbation and evaluated quantity in an algorithmic stability claim.

**Mathematical reading.** Read the margin term of a supplied bound and the change of loss after replacing one observation. No proof of either bound is expected.

**Planned worked example.** Compare two separators with the same training error and different normalized margins.

**Independent exercise.** Explain why stable clustering across seeds in Module 13 does not by itself imply algorithmic stability under replacement of data.

### 04 · When a guarantee is inconclusive

Return to Module 02 curves with the vocabulary to critique the strength of a guarantee.

#### 4.1 No-free-lunch theorem

Recall the limits of averaging over problems in no-free-lunch statements.

#### 4.2 Double descent, benign overfitting and the limits of uniform convergence

Separate the shape of a risk curve from the success of a particular interpolating solution. Identify when a class-wide bound is too loose to explain either.

**Mathematical reading.** Interpret a bound larger than the maximum possible classification error. Separate a sufficient bound from a necessary condition.

**Planned worked example.** Read two interpolating fits with different test errors and a common uninformative bound.

**Independent exercise.** Reject a universal claim about interpolation and state which assumptions would have to be specified.

## Practical work and verification

**Syllabus status.** None. Optionally, an empirical estimate of Rademacher complexity by fitting random labels.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply to any optional code.

### P1 Optional random-label estimate

**After chapter 04.** Only if desired, fit a restricted class to repeated random signs on fixed inputs. State the score scaling, fitting accuracy and number of repetitions.

**Verification.** On a tiny finite class compare each attained correlation with enumeration and a NumPy maximum. Explain why a heuristic fit may underestimate the supremum. No experiment is required for mastery.

## Visualization plan

Reuse a static Module 02 curve only to distinguish measured risk from an upper bound. A tiny labeling table suffices for shattering. No new interactive demonstration is needed.

## Research connection

Which assumptions might break when benchmark prompts are selected adaptively? Identify a claim that the observed score alone cannot justify.

## Mastery assessment

Match a guarantee to its complexity measure and explain why interpolation alone does not imply benign overfitting. Check that the learner distinguishes a property of the class from a property of one fitted rule.

**Transfer check.** Read a short unfamiliar guarantee. Identify the probability statement, comparator and population, and name one inference it cannot support. Recognition and explanation are sufficient.

## Handoff

Carry the habit of naming assumptions into graphs that encode dependence. Learning-theory proofs are unnecessary for reading these graphs.

Previous · [Clustering](../13-clustering/00-module-map.md) · Next · [Probabilistic Graphical Models](../15-probabilistic-graphical-models/00-module-map.md)

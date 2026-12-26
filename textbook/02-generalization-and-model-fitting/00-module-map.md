# Module 2 — Generalization and Model Fitting

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-02) · [Progress](../../progress.md)

**Part I · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Defend a tuning decision on independent data and identify when class assumptions fail.
- Separate the target, hypothesis class, objective and selection procedure.
- Explain a measured error curve using repeated fits and a stated noise model.

## Prerequisites and dependencies

01 — Compute expectations and sample averages, solve least squares and distinguish a fitted parameter from a population quantity.

Use the least-squares procedure from Module 01 for curve experiments. No penalized solver from Module 03 is assumed. Leave formal guarantee vocabulary to Module 14.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · What counts as learning? | Entry skills | — |
| 02 · What the observations leave open | 01 | — |
| 03 · Fit and selection | 01, 02 | — |
| 04 · Why training error can mislead | 03 | P1, P2 |
| 05 · Controlling complexity | 04 | P3 |
| 06 · Limits of the argument | 04, 05 | — |

### 01 · What counts as learning?

Start with what the observations reveal and what remains unknown.

#### 1.1 Learning as function estimation

Separate the unknown relationship, noisy observations and the rule returned by a learner.

#### 1.2 Supervised and unsupervised settings

Compare predicting a labelled outcome with finding structure in unlabelled inputs.

#### 1.3 Discriminative and generative formulations

Identify the distributions each formulation must estimate. Defer fitting specific models to Module 03.

**Derivations and proof goals.** Express a target function and the distribution of observations. Factor a joint law two ways to contrast the prediction and generation questions.

**Planned worked example.** Use four pairs of prompt length and correctness. Hide the labels and list which questions still have answers.

**Independent exercise.** Choose between estimating a conditional distribution and modelling the joint distribution for a new task. Identify the missing information in each case.

### 02 · What the observations leave open

A learning problem needs a set of candidate answers before a loss can select one.

#### 2.1 Hypothesis space and inductive bias

Compare two classes that fit all observations and disagree elsewhere.

#### 2.2 Concept learning, version spaces and candidate elimination, as course background

Trace candidate elimination as historical background. Limit the exercise to a small, realizable concept class.

**Derivations and proof goals.** Order a finite hypothesis set by generality. Prove that filtering by a new example can only shrink the version space under fixed, noise-free assumptions.

**Planned worked example.** Trace the most general and most specific consistent rules after two positive and one negative example on binary attributes.

**Independent exercise.** Construct conflicting labels that empty the space. Explain why a preference among surviving hypotheses is necessary.

### 03 · Fit and selection

Choose the criterion before looking at held-out outcomes.

#### 3.1 Loss functions and their properties

Compare loss shape, sensitivity and the prediction each loss rewards. For two simple losses, identify their population minimizers.

#### 3.2 Empirical risk minimization

Distinguish optimization over a class from estimation of a fixed rule's performance.

#### 3.3 Training, validation and test discipline

Assign fitting, hyperparameter choice and final reporting to separate data.

**Derivations and proof goals.** Derive population and empirical risks. Prove unbiasedness of the sample average for a fixed predictor under independent, identically distributed sampling. Identify why the argument fails after fitting on that sample.

**Planned worked example.** Evaluate two rules on three cases using absolute and squared loss. Change one outlier and recalculate the winning rule.

**Independent exercise.** Design a split for paraphrase families. Expose leakage in a selection procedure and specify when the final test set may be opened.

### 04 · Why training error can mislead

Use repeated samples to explain gaps that one split cannot diagnose.

#### 4.1 Overfitting and underfitting

Differentiate poor fit on both partitions from a fit that fails on new cases.

#### 4.2 Capacity and complexity

Separate class richness from the effective flexibility of a fitted procedure.

#### 4.3 Bias–variance decomposition

Track randomness in the fitted rule separately from noise in a future response.

**Derivations and proof goals.** Expand expected squared prediction error at a fixed input. Prove cancellation of the cross terms with a fresh response and conditional mean-zero noise.

**Planned worked example.** Use three fitted predictions at one input and a known conditional mean. Compare average squared error with squared bias plus variance before adding noise.

**Independent exercise.** Predict the effect of doubling training size at fixed capacity. Explain why the decomposition cannot be transferred unchanged to classification error.

### 05 · Controlling complexity

Use the source of error to motivate a controlled change to the learner.

#### 5.1 Regularization

Trace the trade between data fit and a penalty without rederiving the solvers in Module 03.

#### 5.2 Structural risk minimization

Compare penalizing a parameter with choosing among classes by a risk bound.

**Derivations and proof goals.** Prove that optimal training loss cannot increase when the hypothesis classes are nested. Derive how increasing a nonnegative penalty coefficient changes the unscaled penalty and unpenalized loss at global optima by comparing two optimality inequalities.

**Planned worked example.** Choose among nested polynomial classes using a small table of empirical risks and complexity penalties.

**Independent exercise.** Find a penalty setting that changes the selected class. Explain why the comparison does not imply monotone test error.

### 06 · Limits of the argument

Test extrapolations about model size against cases where their assumptions fail.

#### 6.1 No-free-lunch theorem

State the averaging distribution and the role of inductive bias.

#### 6.2 Double descent

Locate the interpolation threshold and separate training fit from risk on independent observations.

**Derivations and proof goals.** Prove the finite uniform-label version of no free lunch by pairing unseen label assignments. Distinguish this averaging claim from an empirical shape of a risk curve.

**Planned worked example.** Sketch two error curves near an interpolation threshold, one with a second decline and one without it.

**Independent exercise.** Identify what prior knowledge breaks the uniform-label argument. Reject an unsupported claim that every increase in capacity produces double descent.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Repeated fits

**After chapter 04.** Resample training data from a known regression function, keeping evaluation inputs fixed. Vary capacity. Estimate squared bias and prediction variance across fits at each input.

**Verification.** Use a common divisor for the finite collection of fits. Check the decomposition against direct mean squared deviation from the noiseless function and compare variance with NumPy. Add irreducible noise only for future responses.

### P2 Learning curve

**After chapter 04.** At a fixed fitting rule increase training size across repeated draws. Hold the evaluation population constant and record dispersion.

**Verification.** Audit sample counts, split identifiers and seed replay. Compare a fixed split sequence with scikit-learn learning curves using the same loss and training subsets.

### P3 Penalty sweep

**After chapter 05.** At fixed training size and high capacity, span weak to strong penalization. Record the selected setting before opening the test data.

**Verification.** Match scikit-learn loss scaling and intercept treatment. Show both fitting regimes on a controlled example and report when either regime or a second descent is absent on new data.

## Visualization plan

**Static.** Plot resampled bias–variance curves, then training and validation loss against size, capacity and penalty in separate panels. Keep the other settings fixed to distinguish their effects.

Interactive capacity control after chapter 4. Hold the sample and axes fixed as flexibility changes. Show how the fitted function and held-out loss move together. Preserve the three static curves for comparison.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

If prompt variants recur across partitions, what kind of generalization can the reported result support?

## Mastery assessment

Derive the squared-loss decomposition, diagnose a tuning decision that used the test set and defend a choice on a fresh sample. Submit the curve study and a split log.

**Transfer check.** Given an unfamiliar tuning log, reconstruct the information available at each step. Reject any result chosen on the test set, justify a fresh comparison and predict which error component will change when data are added.

## Handoff

Carry a fixed split and a loss into explicit linear and probabilistic models. Separate changes to the model from changes to evaluation.

Previous · [Mathematical Foundations](../01-mathematical-foundations/00-module-map.md) · Next · [Linear and Logistic Models](../03-linear-and-logistic-models/00-module-map.md)

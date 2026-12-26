# Module 3 — Linear and Logistic Models

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-03) · [Progress](../../progress.md)

**Part I · Deep** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Fit continuous and categorical targets and justify a prediction rule under regularization, unequal class frequencies and unequal error costs.
- Recover each solver update from its objective and check it numerically.
- Separate what the score estimates from how a class decision is made.

## Prerequisites and dependencies

01 — Use projections, the pseudo-inverse, derivatives and coordinate updates. 02 — Choose losses and tune penalties without touching test data.

Reuse the optimization tools from Module 01. Apply the formulation distinction from Module 02 to actual sample-size comparisons. Keep the evaluation split fixed until Module 04.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 02](../02-generalization-and-model-fitting/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Deep**. Start each chapter with a prediction. Develop the derivations and proofs below, then check the result by hand and in code. Pair each planned exercise with a worked solution and a fresh transfer problem.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · From features to fitted values | Entry skills | — |
| 02 · Penalties and sparsity | 01 | P1, P2 |
| 03 · Binary probability models | 01 | — |
| 04 · Iterative fitting and multiple classes | 03 | P3 |
| 05 · Learning assumptions and decisions | 03, 04 | — |
| 06 · Linear probes | 02, 05 | P4 |

### 01 · From features to fitted values

Reuse Module 01 geometry to explain what a statistical model estimates.

#### 1.1 Linear basis function models

Build the design matrix and distinguish fixed basis functions from fitted weights.

#### 1.2 Least squares as maximum likelihood under Gaussian noise

Track which terms can be dropped when optimizing the log likelihood over weights.

#### 1.3 Normal equations and their projection geometry

Interpret the residual as orthogonal to the feature span.

#### 1.4 Rank deficiency and the pseudo-inverse

Compare the family of solutions with the minimum-norm choice.

**Derivations and proof goals.** Derive the squared-loss likelihood equivalence for independent Gaussian errors of common variance. Recover normal equations by differentiation. Prove fitted values are unique even when the minimizing weights differ.

**Planned worked example.** Fit an intercept and a slope to three points, duplicate a column and compare the predictions of two coefficient vectors.

**Independent exercise.** Construct a nonlinear feature of the input that leaves the model linear in its weights. Show exactly where unequal noise variances change the likelihood argument.

### 02 · Penalties and sparsity

Once nonuniqueness is visible, ask what a penalty selects.

#### 2.1 Ridge regression, the Lasso and elastic net

Compare the three objectives using one loss normalization and an explicit intercept policy.

#### 2.2 Sparsity

Distinguish exact zeros, small coefficients and instability of the selected support.

**Derivations and proof goals.** Derive ridge normal equations and prove uniqueness for a positive penalty on all coordinates. Derive a Lasso coordinate update using the subgradient at zero. Identify the extra quadratic term for elastic net.

**Planned worked example.** Use two standardized, correlated predictors. Follow one coefficient through the threshold where it becomes zero.

**Independent exercise.** Rescale one feature and diagnose the changed penalty. Explain when an unpenalized intercept requires a separate uniqueness argument.

### 03 · Binary probability models

Replace the continuous response model before choosing its optimizer.

#### 3.1 Logistic regression and likelihood

Specify the log odds, sigmoid link and binary likelihood.

#### 3.2 Gradient and Hessian

Connect curvature and feature rank to finite-sample fitting behavior.

**Derivations and proof goals.** Derive the Bernoulli negative log likelihood, gradient and Hessian. Prove convexity using the weighted quadratic form and distinguish strict curvature from existence of a finite optimum.

**Planned worked example.** Evaluate two logits, their probabilities and the gradient of the loss on a two-row design matrix.

**Independent exercise.** Give a separable sample for which the loss keeps falling as the coefficient grows. Check an extreme logit with a stable expression.

### 04 · Iterative fitting and multiple classes

Use binary curvature to explain a solver, then revisit probability normalization for several outcomes.

#### 4.1 Iteratively reweighted least squares

Compare one curvature-based update with plain gradient descent on the same binary objective.

#### 4.2 Softmax regression for K classes

Generalize normalization and likelihood to K mutually exclusive classes.

**Derivations and proof goals.** Derive the working response and weights for an iteratively reweighted least squares step from Newton's system. Derive the softmax gradient and prove invariance to a common logit shift.

**Planned worked example.** Perform one weighted step at zero initialization. Compute probabilities for three classes before and after adding a constant.

**Independent exercise.** Diagnose a nearly singular weighted system. Choose a reference class and explain which ambiguity it removes.

### 05 · Learning assumptions and decisions

Separate how probabilities were estimated from the action taken on them.

#### 5.1 Generative and discriminative estimation and their sample complexity

Compare generative and discriminative learning curves at matched training sizes and evaluation targets.

#### 5.2 Class imbalance, thresholding and cost-sensitive loss

Separate class frequency, reweighting and threshold choice.

**Derivations and proof goals.** Derive posterior odds from class conditionals and prior odds. Under stated model assumptions compare sample requirements for reaching a fixed error. Derive a binary decision threshold from the two error costs.

**Planned worked example.** Use unequal false-positive and false-negative costs to make two decisions from the same predicted probability.

**Independent exercise.** Design a learning-curve comparison with limited data and misspecified class conditionals. Explain why no universal winner follows.

### 06 · Linear probes

Apply the preceding fitting decisions with features held fixed.

#### 6.1 Linear probes fitted on learned representations

Distinguish prediction from a learned representation from a causal claim about the model.

**Derivations and proof goals.** Express a probe as a linear function of frozen features. Show how invertible coordinate changes preserve attainable linear scores and can change a fixed norm penalty.

**Planned worked example.** Compare two coordinate scalings of the same two-dimensional embeddings and adjust the coefficients by hand.

**Independent exercise.** Specify a control that tests whether prompt length alone explains the probe result. Bound the interpretation of an above-chance score.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Quadratic penalty

**After chapter 02.** Solve the ridge system on collinear features at several positive penalties. Keep preprocessing inside the training split.

**Verification.** Compare fitted values with scikit-learn Ridge. Verify stationarity and the treatment of an unpenalized intercept.

### P2 Sparse updates

**After chapter 02.** Cycle through coordinates with soft thresholding. Track the objective and stop by a stated optimality tolerance.

**Verification.** Compare predictions and objective with scikit-learn Lasso under matched scaling. Check inactive-coordinate inequalities and define the zero-column policy.

### P3 Logistic fitting

**After chapter 04.** Implement stable binary loss and gradient descent. Contrast an overlapping sample with a separable sample.

**Verification.** Check a directional derivative and compare probabilities with a converged library model on the regularized case. Flag nonconvergence instead of comparing divergent coefficients.

### P4 Frozen representation probe

**After chapter 06.** Use pre-computed embeddings, a training-only transform and one fixed evaluation protocol. Vary the class cost without retraining the encoder.

**Verification.** Verify label alignment and split isolation. Compare with a library linear predictor and a label-shuffled training control. Retain held-out scores.

## Visualization plan

**Static.** Compare coefficient paths on the same correlated features to show how shrinkage differs from exact zeros.

Interactive penalty slider after chapter 2. Hold scales and target fixed, move the penalty through a zero crossing and mark the Lasso coefficient that vanishes. Compare with the static ridge path.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Which feature information is linearly readable? Explain why successful decoding alone cannot establish how a language model uses that information.

## Mastery assessment

Derive the ridge system and a Lasso coordinate update. Calculate one probability and a cost-based decision by hand. Submit solver comparisons and a held-out probe report.

**Transfer check.** On unseen frozen features, choose a solver, defend the regularization and threshold, verify convergence and demonstrate one interpretation the data cannot justify.

## Handoff

Pass scores, probabilities, targets and split assignments to the evaluation module so threshold and metric choices can be audited.

Previous · [Generalization and Model Fitting](../02-generalization-and-model-fitting/00-module-map.md) · Next · [Performance Estimation and Metrics](../04-performance-estimation-and-metrics/00-module-map.md)

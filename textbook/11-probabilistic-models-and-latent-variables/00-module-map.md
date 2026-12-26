# Module 11 — Probabilistic Models and Latent Variables

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-11) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 5 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Use probability models to classify observations and explain how unobserved variables change estimation.
- Distinguish posterior uncertainty, latent membership and a predicted class.
- Check a mixture fit and a count classifier against independent calculations.

## Prerequisites and dependencies

01 — Use conditional distributions, likelihood and Gaussian calculations. 03 — Compare generative and discriminative fitting. 05 — Interpret uncertainty.

Start with Module 01 likelihood and conjugacy. The new work is sequential prediction and inference with hidden variables. Introduce the logarithm inequality used for the bound before deriving EM.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 05](../05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Working knowledge**. Require the selected calculations and justifications below, practical interpretation and the specified implementations. Use the examples as models for separate exercises with worked answers.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Updating a model | Entry skills | — |
| 02 · Counting text events | 01 | P2 |
| 03 · Unobserved membership | 01 | — |
| 04 · Fitting a mixture | 03 | P1 |
| 05 · Restricted posterior families | 04 | — |

### 01 · Updating a model

Reuse conjugacy from Module 01 to distinguish beliefs about coefficients from predictions of outcomes.

#### 1.1 Bayes' rule in estimation

Connect the likelihood, prior and normalizing evidence in Bayes' rule.

#### 1.2 Conjugate priors and sequential updating

Track the posterior as the prior for the next independent observation.

#### 1.3 Bayesian linear regression and the predictive distribution

Distinguish Bayesian linear regression parameters from a predictive distribution.

#### 1.4 Laplace approximation

Interpret the mode and negative log-posterior Hessian in the Laplace approximation.

**Selected mathematics.** Complete the square for a Gaussian likelihood and prior. Derive the predictive variance by total variance. Identify the curvature used in a local Laplace approximation.

**Planned worked example.** Update a one-coefficient regression after two measurements. Compare the sequential and joint updates.

**Independent exercise.** Explain which uncertainty remains if the coefficient is known. Sketch a posterior shape for which a local Gaussian summary is misleading.

### 02 · Counting text events

Turn the general update into a classification decision under explicit feature assumptions.

#### 2.1 Multinomial and Bernoulli event models

Compare multinomial and Bernoulli Naïve Bayes event models and conditional independence.

#### 2.2 Laplace smoothing as a Dirichlet prior

Interpret Laplace smoothing as prior counts and distinguish it from the Laplace approximation.

**Selected mathematics.** Derive multinomial log scores and add-one predictive probabilities under a symmetric Dirichlet prior. Contrast presence and absence terms under a Bernoulli model.

**Planned worked example.** Score two short documents with repeated words, an absent token and a word absent from one class during training.

**Independent exercise.** Find a duplication that affects counts but leaves binary features unchanged. Distinguish a fixed vocabulary from unseen test terms.

### 03 · Unobserved membership

Move from known training labels to a probability distribution over latent assignments.

#### 3.1 Latent variable models

Identify observed and latent variables and the joint model.

#### 3.2 Mixture distributions

Form a mixture distribution with normalized nonnegative weights.

#### 3.3 Gaussian mixture models and soft assignment

Read Gaussian component parameters and soft membership probabilities.

**Selected mathematics.** Marginalize a categorical component label and derive responsibilities by Bayes' rule. Relate effective counts to weighted component means.

**Planned worked example.** For a two-component mixture with supplied density values, normalize the two weights for one observation.

**Independent exercise.** Swap component names without changing the density. Explain why a soft assignment need not identify a real subgroup.

### 04 · Fitting a mixture

Use the assignment distribution to turn a difficult likelihood into tractable updates.

#### 4.1 Expectation-maximization derived from the evidence lower bound

Derive expectation-maximization from successive bound maximization.

#### 4.2 Monotonic convergence and local optima

Inspect monotonicity, stopping criteria and sensitivity to initialization.

**Selected mathematics.** Introduce divergence as the gap between log evidence and a variational bound. Derive the evidence lower bound (ELBO), its tight E-step and the Gaussian M-step. Justify nondecrease under exact updates without promising a global or finite optimum.

**Planned worked example.** Compute one iteration on three scalar observations using given initial parameters. Compare the bound before and after the update.

**Independent exercise.** Diagnose a component shrinking around one observation. Separate numerical failure, singular fits and distinct local optima.

### 05 · Restricted posterior families

Reuse the bound when the exact posterior update is unavailable.

#### 5.1 Variational inference and the mean-field approximation

Compare exact latent assignments in EM with an explicitly restricted variational approximation.

**Selected mathematics.** Read the mean-field product restriction and identify the term held fixed in one coordinate update. No general inference engine is needed.

**Planned worked example.** Contrast a correlated posterior table with the product of its marginals.

**Independent exercise.** Identify a dependence the product family cannot express and explain which uncertainty claim needs caution.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 Gaussian mixture EM from scratch

**After chapter 04.** Use stable log probabilities for responsibilities. Update weights, means and covariances and plot the evidence lower bound at the same stage of each iteration. Repeat with different initializations.

**Verification.** Check sums, degenerate components and covariance singularity. On a nonsingular example match scikit-learn GaussianMixture initialization and covariance settings and assert predictive log-density agreement. Check ELBO monotonicity within tolerance for exact updates.

### P2 Multinomial text model

**After chapter 02.** Fit a multinomial Naïve Bayes text classifier with a fixed training vocabulary. Compute smoothed class-conditional counts and log predictions. Test repeated and absent tokens on held-out documents.

**Verification.** Assert agreement with scikit-learn MultinomialNB using the same smoothing, class priors and vocabulary. Test an all-zero document and probability normalization.

## Visualization plan

**Static.** Plot component contours on fixed data and an ELBO trace by iteration for each start. Show why similar final values can hide different assignments.

Plot the ELBO at each iteration for fixed data and distinct initializations. An optional step control links one selected iteration to its component contours and soft assignments without changing the run.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Can a mixture of response features support a claim about distinct reasoning strategies? State what evidence the fitted components leave unresolved.

## Mastery assessment

Compute one posterior and one responsibility update. Explain the approximation in a chosen posterior fit. Submit the classifier check and initialization study.

**Transfer check.** Inspect a new mixture trace and text prediction. Explain one source of non-identifiability, one numerical fault and one modelling assumption. Justify which quantity should be compared across runs.

## Handoff

Use Gaussian latent-variable reasoning to interpret probabilistic dimensionality reduction and compare it with geometric reconstruction.

Previous · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md) · Next · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md)

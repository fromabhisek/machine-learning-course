# Module 11 — Probabilistic Models and Latent Variables

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-11) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 5 hours in the original plan · Provisional

## Objective

Use probability models to classify observations and explain how unobserved variables change estimation.

## Prerequisites and earlier modules

01 — Use conditional distributions, likelihood and Gaussian calculations. 03 — Compare generative and discriminative fitting. 05 — Interpret uncertainty.

## Provisional chapter sequence

### 01 Updating beliefs

Follow the posterior through sequential updates. Distinguish uncertainty in a regression coefficient from uncertainty in a future observation.

**Scope** — Bayes' rule in estimation; conjugate priors and sequential updating; Bayesian linear regression and the predictive distribution; the Laplace approximation.

### 02 Conditional independence

Contrast counts with presence indicators. Connect add-one smoothing to a symmetric Dirichlet prior for multinomial event probabilities.

**Scope** — Naïve Bayes, multinomial and Bernoulli event models, and Laplace smoothing as a Dirichlet prior.

### 03 Hidden membership

Use a latent component label to move from mixtures to soft assignments.

**Scope** — latent variable models; mixture distributions; Gaussian mixture models and soft assignment.

### 04 What the updates optimize

Derive expectation-maximization (EM) from the evidence lower bound (ELBO). Explain why monotonic improvement need not find the global optimum.

**Scope** — expectation-maximization derived from the evidence lower bound; monotonic convergence and local optima.

### 05 Approximate inference

Interpret variational inference and the restrictions of a mean-field approximation.

**Scope** — variational inference and the mean-field approximation.

## Practice and verification

- **P1** — Gaussian mixture EM implemented from scratch, with the evidence lower bound plotted per iteration.
- **P2** — a multinomial Naïve Bayes text classifier.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library.

- **Implementation and experiment** — Implement Gaussian mixture EM from scratch. Compute and plot the ELBO at a consistent point in every iteration. Fit a multinomial Naïve Bayes text classifier and compare its class probabilities with a library.
- **Checks** — Check normalized probabilities, unseen counts with smoothing, nondecreasing ELBO and observed likelihood for exact EM updates within tolerance and singular covariance handling. Compare mixture fits independently of component numbering.
- **Visual plan** — Plot component contours on fixed data and an ELBO trace by iteration for each start. Show why similar final values can hide different assignments.

## Exercises and deliverables

Compute one posterior and one responsibility update. Explain the approximation in a chosen posterior fit. Submit the classifier check and initialization study.

## Research connection

Can a mixture of response features support a claim about distinct reasoning strategies? State what evidence the fitted components leave unresolved.

## Handoff

Use Gaussian latent-variable reasoning to interpret probabilistic dimensionality reduction and compare it with geometric reconstruction.

Previous · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md) · Next · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md)

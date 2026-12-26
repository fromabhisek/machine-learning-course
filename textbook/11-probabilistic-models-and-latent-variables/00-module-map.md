# Module 11 — Probabilistic Models and Latent Variables

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part IV · Working knowledge** · Planning map

## Objective

Use probability models to classify observations and explain how unobserved variables change estimation.

## Prerequisites and earlier modules

01 — Use conditional distributions, likelihood and Gaussian calculations. 03 — Compare generative and discriminative fitting. 05 — Interpret uncertainty.

## Syllabus coverage

**Topics** — Bayes, conjugacy, Bayesian regression, Laplace approximation, Naive Bayes, mixtures, GMM, EM, ELBO, local optima, variational inference and mean-field.

**Required practical work** — GMM EM and multinomial Naive Bayes.

## Provisional chapter sequence

1. **Updating beliefs** — Apply Bayes' rule, conjugacy and Bayesian regression. Inspect the local Gaussian idea behind the Laplace approximation.
2. **Conditional independence** — Derive multinomial Naive Bayes scores for count data.
3. **Hidden membership** — Explain mixtures, Gaussian mixture models (GMMs) and expectation–maximization (EM) updates.
4. **What the updates optimize** — Relate the evidence lower bound (ELBO) to EM and local optima.
5. **Approximate inference** — Interpret variational inference and the restrictions of a mean-field approximation.

## Practice and verification

- **Implementation and experiment** — Implement multinomial Naive Bayes and GMM EM in a notebook. Compare text-count predictions with a library and repeat mixture fits from different initializations.
- **Checks** — Check normalized probabilities, unseen counts with smoothing, nondecreasing likelihood for exact EM updates within tolerance and singular covariance handling. Compare mixture fits independently of component numbering.
- **Visual plan** — Plot component contours on fixed data and a likelihood trace for each start. Show why similar final values can hide different assignments.

## Exercises and deliverables

Compute one posterior and one responsibility update. Explain the approximation in a chosen posterior fit. Submit the classifier check and initialization study.

## Research connection

Can a mixture of response features support a claim about distinct reasoning strategies? State what evidence the fitted components leave unresolved.

## Handoff

Use Gaussian latent-variable reasoning to interpret probabilistic dimensionality reduction and compare it with geometric reconstruction.

Previous · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md) · Next · [Dimensionality Reduction and Representation Analysis](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md)

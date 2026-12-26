# Syllabus coverage

[Original syllabus](syllabus-source.md) · [Canonical syllabus](syllabus.md) · [Roadmap](course-roadmap.md) · [Module index](module-index.md) · [Progress](../progress.md)

Read the first column as the original file’s line number and, after a dot, the clause number within that line. Each semicolon separates clauses. Lists inside a clause stay together and share the linked location. Module 1 uses its existing subchapter numbers. Other maps use provisional chapter headings and numbered practical items. These are teaching commitments. Check the tracker for completed work.

## Course and part requirements

| Source | Original requirement | Location |
|---|---|---|
| 1–2 | Machine Learning Syllabus · Nov 30, 2026 · @Abhisek Kar | [Canonical heading and attribution](syllabus.md) |
| 3 | Sixteen classical ML modules, approximately 60 hours, for LLM reasoning and security research | [Roadmap](course-roadmap.md) and the research questions in each map |
| 3 | Deep, Working knowledge or Recognize, with practical work specified for each module | [Index](module-index.md) and each module heading and practical plan below |
| 3 | Verify every from-scratch implementation against a reference library by assertion | [Common implementation rules](course-roadmap.md#implementation-rules) and each map’s verification section |
| 3 | Python, NumPy, scikit-learn and matplotlib throughout, one repository and one directory per module | [Implementation rules](course-roadmap.md#implementation-rules) and [module directories](module-index.md) |
| 4 | Part I: Core Toolkit (14 hours) | [01](../textbook/01-mathematical-foundations/00-module-map.md) · [02](../textbook/02-generalization-and-model-fitting/00-module-map.md) · [03](../textbook/03-linear-and-logistic-models/00-module-map.md) |
| 16 | Part II: Measurement and Empirical Inference (12 hours) | [04](../textbook/04-performance-estimation-and-metrics/00-module-map.md) · [05](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · [06](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md) |
| 30 | Part III: Causality and Distribution Shift (8 hours) | [07](../textbook/07-causal-inference-and-mediation/00-module-map.md) · [08](../textbook/08-distribution-shift-and-robustness/00-module-map.md) |
| 37 | Part IV: Methods at Working Depth (20 hours) | [09](../textbook/09-kernel-methods-and-svm/00-module-map.md) · [10](../textbook/10-trees-and-ensembles/00-module-map.md) · [11](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) · [12](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · [13](../textbook/13-clustering/00-module-map.md) |
| 54 | Part V: Reference Topics (6 hours) | [14](../textbook/14-statistical-learning-theory/00-module-map.md) · [15](../textbook/15-probabilistic-graphical-models/00-module-map.md) · [16](../textbook/16-learning-beyond-full-supervision/00-module-map.md) |

## Module 01

**Mathematical Foundations** · Part I · Deep

| Source | Requirement | Map location |
|---|---|---|
| 5 | Module 1 — Mathematical Foundations (6 hours) · Deep | [Module overview](../textbook/01-mathematical-foundations/00-module-map.md) |
| 6.1 | Linear algebra · Vector spaces, basis and rank | [§2.4 and 3.1](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.2 | Linear algebra · inner products, norms and orthogonality | [§1.3 and 3.1](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.3 | Linear algebra · orthogonal projection onto a subspace | [§3.2](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.4 | Linear algebra · the Moore–Penrose pseudo-inverse | [§5.5](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.5 | Linear algebra · eigenvalues and eigenvectors | [§5.1](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.6 | Linear algebra · the spectral theorem | [§5.2](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.7 | Linear algebra · positive semi-definiteness | [§5.3](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.8 | Linear algebra · quadratic forms | [§5.2](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.9 | Linear algebra · the singular value decomposition and low-rank approximation | [§5.4 and 5.6](../textbook/01-mathematical-foundations/00-module-map.md#linear-algebra) |
| 6.10 | Linear algebra · matrix calculus and gradients of matrix expressions. | [§11.3–11.5](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 7.1 | Probability and statistics · Random variables | [§7.1](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.2 | Probability and statistics · expectation, variance and covariance | [§7.4 and 8.3](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.3 | Probability and statistics · the multivariate Gaussian, conditioning and marginalization | [§10.1–10.3](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.4 | Probability and statistics · exponential families and sufficient statistics | [§9.7](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.5 | Probability and statistics · maximum likelihood and maximum a posteriori estimation | [§9.7–9.8](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.6 | Probability and statistics · conjugate priors | [§9.8](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.7 | Probability and statistics · bias, variance and consistency of estimators | [§9.3](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.8 | Probability and statistics · Markov, Chebyshev and Hoeffding inequalities | [§9.4](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.9 | Probability and statistics · laws of large numbers | [§9.5](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.10 | Probability and statistics · the central limit theorem | [§9.5](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 7.11 | Probability and statistics · the bootstrap. | [§9.6](../textbook/01-mathematical-foundations/00-module-map.md#probability-and-statistics) |
| 8.1 | Optimization · Convex sets and functions | [§12.2](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.2 | Optimization · first- and second-order conditions | [§12.3](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.3 | Optimization · gradient descent and convergence rates | [§13.1–13.2](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.4 | Optimization · stochastic gradient descent, mini-batching and momentum | [§13.3](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.5 | Optimization · Newton and quasi-Newton methods | [§13.5](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.6 | Optimization · constrained optimization | [§14.1](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.7 | Optimization · the Lagrangian | [§14.2](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.8 | Optimization · weak and strong duality | [§14.3–14.4](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.9 | Optimization · Karush–Kuhn–Tucker conditions | [§14.4](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.10 | Optimization · subgradients and proximal operators | [§12.5 and 13.6](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 8.11 | Optimization · coordinate descent. | [§13.7](../textbook/01-mathematical-foundations/00-module-map.md#matrix-calculus-and-optimization) |
| 9.1 | Practical · Least squares by normal equations, QR and the singular value decomposition, compared for numerical conditioning | [Lab A](../textbook/01-mathematical-foundations/00-module-map.md#lab-a) |
| 9.2 | Practical · gradient descent, stochastic gradient descent and momentum on a single convergence plot | [Lab C](../textbook/01-mathematical-foundations/00-module-map.md#lab-c) |
| 9.3 | Practical · verification of the Gaussian conditional formula by sampling. | [Lab B](../textbook/01-mathematical-foundations/00-module-map.md#lab-b) |

## Module 02

**Generalization and Model Fitting** · Part I · Deep

| Source | Requirement | Map location |
|---|---|---|
| 10 | Module 2 — Generalization and Model Fitting (4 hours) · Deep | [Module overview](../textbook/02-generalization-and-model-fitting/00-module-map.md) |
| 11.1 | Topics · Learning as function estimation | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.2 | Topics · the supervised and unsupervised settings | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.3 | Topics · hypothesis space and inductive bias | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.4 | Topics · concept learning, version spaces and candidate elimination, as course background | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.5 | Topics · empirical risk minimization | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.6 | Topics · loss functions and their properties | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.7 | Topics · training, validation and test discipline | [02 · Which data may influence which decision?](../textbook/02-generalization-and-model-fitting/00-module-map.md#02-which-data-may-influence-which-decision) |
| 11.8 | Topics · overfitting and underfitting | [02 · Which data may influence which decision?](../textbook/02-generalization-and-model-fitting/00-module-map.md#02-which-data-may-influence-which-decision) |
| 11.9 | Topics · capacity and complexity | [03 · Capacity and error](../textbook/02-generalization-and-model-fitting/00-module-map.md#03-capacity-and-error) |
| 11.10 | Topics · the bias–variance decomposition | [03 · Capacity and error](../textbook/02-generalization-and-model-fitting/00-module-map.md#03-capacity-and-error) |
| 11.11 | Topics · regularization | [04 · Controlling complexity](../textbook/02-generalization-and-model-fitting/00-module-map.md#04-controlling-complexity) |
| 11.12 | Topics · structural risk minimization | [04 · Controlling complexity](../textbook/02-generalization-and-model-fitting/00-module-map.md#04-controlling-complexity) |
| 11.13 | Topics · the no-free-lunch theorem | [05 · Limits of the simple picture](../textbook/02-generalization-and-model-fitting/00-module-map.md#05-limits-of-the-simple-picture) |
| 11.14 | Topics · discriminative and generative formulations | [01 · From functions to fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md#01-from-functions-to-fitting) |
| 11.15 | Topics · double descent. | [05 · Limits of the simple picture](../textbook/02-generalization-and-model-fitting/00-module-map.md#05-limits-of-the-simple-picture) |
| 12.1 | Practical · Bias–variance curves estimated by resampling | [Required · P1](../textbook/02-generalization-and-model-fitting/00-module-map.md#practice-and-verification) |
| 12.2 | Practical · a learning curve over training-set size | [Required · P2](../textbook/02-generalization-and-model-fitting/00-module-map.md#practice-and-verification) |
| 12.3 | Practical · a regularization sweep spanning underfitting to overfitting. | [Required · P3](../textbook/02-generalization-and-model-fitting/00-module-map.md#practice-and-verification) |

## Module 03

**Linear and Logistic Models** · Part I · Deep

| Source | Requirement | Map location |
|---|---|---|
| 13 | Module 3 — Linear and Logistic Models (4 hours) · Deep | [Module overview](../textbook/03-linear-and-logistic-models/00-module-map.md) |
| 14.1 | Topics · Linear basis function models | [01 · Linear basis models](../textbook/03-linear-and-logistic-models/00-module-map.md#01-linear-basis-models) |
| 14.2 | Topics · least squares as maximum likelihood under Gaussian noise | [01 · Linear basis models](../textbook/03-linear-and-logistic-models/00-module-map.md#01-linear-basis-models) |
| 14.3 | Topics · the normal equations and their projection geometry | [01 · Linear basis models](../textbook/03-linear-and-logistic-models/00-module-map.md#01-linear-basis-models) |
| 14.4 | Topics · rank deficiency and the pseudo-inverse | [01 · Linear basis models](../textbook/03-linear-and-logistic-models/00-module-map.md#01-linear-basis-models) |
| 14.5 | Topics · ridge regression, the Lasso and elastic net | [02 · Penalized fits](../textbook/03-linear-and-logistic-models/00-module-map.md#02-penalized-fits) |
| 14.6 | Topics · sparsity | [02 · Penalized fits](../textbook/03-linear-and-logistic-models/00-module-map.md#02-penalized-fits) |
| 14.7 | Topics · logistic regression, its likelihood, gradient and Hessian | [03 · Class probabilities](../textbook/03-linear-and-logistic-models/00-module-map.md#03-class-probabilities) |
| 14.8 | Topics · iteratively reweighted least squares | [04 · Fitting logistic models](../textbook/03-linear-and-logistic-models/00-module-map.md#04-fitting-logistic-models) |
| 14.9 | Topics · softmax regression for K classes | [03 · Class probabilities](../textbook/03-linear-and-logistic-models/00-module-map.md#03-class-probabilities) |
| 14.10 | Topics · linear probes fitted on learned representations | [05 · Using a fitted score](../textbook/03-linear-and-logistic-models/00-module-map.md#05-using-a-fitted-score) |
| 14.11 | Topics · generative and discriminative estimation and their sample complexity | [03 · Class probabilities](../textbook/03-linear-and-logistic-models/00-module-map.md#03-class-probabilities) |
| 14.12 | Topics · class imbalance, thresholding and cost-sensitive loss. | [05 · Using a fitted score](../textbook/03-linear-and-logistic-models/00-module-map.md#05-using-a-fitted-score) |
| 15.1 | Practical · Ridge regression | [Required · P1](../textbook/03-linear-and-logistic-models/00-module-map.md#practice-and-verification) |
| 15.2 | Practical · the Lasso by coordinate descent | [Required · P2](../textbook/03-linear-and-logistic-models/00-module-map.md#practice-and-verification) |
| 15.3 | Practical · logistic regression by gradient descent | [Required · P3](../textbook/03-linear-and-logistic-models/00-module-map.md#practice-and-verification) |
| 15.4 | Practical · a linear probe fitted on pre-computed embeddings. | [Required · P4](../textbook/03-linear-and-logistic-models/00-module-map.md#practice-and-verification) |

## Module 04

**Performance Estimation and Metrics** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 17 | Module 4 — Performance Estimation and Metrics (4 hours) · Deep | [Module overview](../textbook/04-performance-estimation-and-metrics/00-module-map.md) |
| 18.1 | Estimation · Hold-out estimation and the variance of its estimate | [01 · Estimating performance](../textbook/04-performance-estimation-and-metrics/00-module-map.md#01-estimating-performance) |
| 18.2 | Estimation · k-fold and leave-one-out cross-validation | [01 · Estimating performance](../textbook/04-performance-estimation-and-metrics/00-module-map.md#01-estimating-performance) |
| 18.3 | Estimation · the choice of k | [01 · Estimating performance](../textbook/04-performance-estimation-and-metrics/00-module-map.md#01-estimating-performance) |
| 18.4 | Estimation · stratification | [01 · Estimating performance](../textbook/04-performance-estimation-and-metrics/00-module-map.md#01-estimating-performance) |
| 18.5 | Estimation · repeated and nested cross-validation | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 18.6 | Estimation · cross-validation for model selection and hyperparameter search | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 18.7 | Estimation · data leakage, group structure and temporal ordering | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 18.8 | Estimation · benchmark contamination | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 18.9 | Estimation · selection versus estimation | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 18.10 | Estimation · selection bias from a reused validation set. | [02 · Selection and contamination](../textbook/04-performance-estimation-and-metrics/00-module-map.md#02-selection-and-contamination) |
| 19.1 | Metrics · Accuracy under class imbalance | [03 · Decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#03-decisions-and-rankings) |
| 19.2 | Metrics · precision, recall and the F measures | [03 · Decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#03-decisions-and-rankings) |
| 19.3 | Metrics · ROC and precision–recall curves | [03 · Decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#03-decisions-and-rankings) |
| 19.4 | Metrics · AUC and its interpretation | [03 · Decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#03-decisions-and-rankings) |
| 19.5 | Metrics · confusion-matrix measures | [03 · Decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#03-decisions-and-rankings) |
| 19.6 | Metrics · proper scoring rules | [04 · Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#04-probability-forecasts) |
| 19.7 | Metrics · log loss and the Brier score | [04 · Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#04-probability-forecasts) |
| 19.8 | Metrics · the calibration–refinement decomposition | [04 · Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#04-probability-forecasts) |
| 19.9 | Metrics · regression metrics and outlier sensitivity. | [05 · Continuous targets](../textbook/04-performance-estimation-and-metrics/00-module-map.md#05-continuous-targets) |
| 20.1 | Practical · k-fold and nested cross-validation implemented directly | [Required · P1](../textbook/04-performance-estimation-and-metrics/00-module-map.md#practice-and-verification) |
| 20.2 | Practical · ROC and precision–recall curves computed from raw scores | [Required · P2](../textbook/04-performance-estimation-and-metrics/00-module-map.md#practice-and-verification) |
| 20.3 | Practical · a worked case in which leakage inflates reported accuracy. | [Required · P3](../textbook/04-performance-estimation-and-metrics/00-module-map.md#practice-and-verification) |

## Module 05

**Uncertainty, Calibration and Conformal Prediction** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 21 | Module 5 — Uncertainty, Calibration and Conformal Prediction (4 hours) · Deep | [Module overview](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) |
| 22.1 | Uncertainty in a measured quantity · Sampling error in an estimated proportion | [01 · Uncertainty in an estimate](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#01-uncertainty-in-an-estimate) |
| 22.2 | Uncertainty in a measured quantity · Wald, Wilson and Clopper–Pearson intervals | [01 · Uncertainty in an estimate](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#01-uncertainty-in-an-estimate) |
| 22.3 | Uncertainty in a measured quantity · bootstrap confidence intervals | [01 · Uncertainty in an estimate](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#01-uncertainty-in-an-estimate) |
| 22.4 | Uncertainty in a measured quantity · variance across random seeds, prompts and orderings | [02 · Sources of variation](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#02-sources-of-variation) |
| 22.5 | Uncertainty in a measured quantity · reporting a rate with its interval. | [01 · Uncertainty in an estimate](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#01-uncertainty-in-an-estimate) |
| 23.1 | Calibration · Calibration as distinct from accuracy | [03 · Reliability](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#03-reliability) |
| 23.2 | Calibration · reliability diagrams | [03 · Reliability](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#03-reliability) |
| 23.3 | Calibration · expected calibration error and binning artefacts | [03 · Reliability](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#03-reliability) |
| 23.4 | Calibration · Platt scaling, isotonic regression and temperature scaling. | [04 · Recalibration](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#04-recalibration) |
| 24.1 | Conformal prediction · Exchangeability and distribution-free marginal coverage | [05 · Prediction sets](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#05-prediction-sets) |
| 24.2 | Conformal prediction · the conformal quantile adjustment | [05 · Prediction sets](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#05-prediction-sets) |
| 24.3 | Conformal prediction · split and full conformal prediction | [05 · Prediction sets](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#05-prediction-sets) |
| 24.4 | Conformal prediction · adaptive prediction sets | [06 · Adaptive sets and regression](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#06-adaptive-sets-and-regression) |
| 24.5 | Conformal prediction · conformalized quantile regression | [06 · Adaptive sets and regression](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#06-adaptive-sets-and-regression) |
| 24.6 | Conformal prediction · conformal prediction under covariate shift. | [06 · Adaptive sets and regression](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#06-adaptive-sets-and-regression) |
| 25.1 | Practical · Wald, Wilson and Clopper–Pearson intervals for an observed success rate | [Required · P1](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#practice-and-verification) |
| 25.2 | Practical · a bootstrap confidence interval | [Required · P2](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#practice-and-verification) |
| 25.3 | Practical · a reliability diagram before and after temperature scaling | [Required · P3](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#practice-and-verification) |
| 25.4 | Practical · split conformal prediction with empirical coverage measured against the target level. | [Required · P4](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#practice-and-verification) |

## Module 06

**Experimental Design and Measurement Validity** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 26 | Module 6 — Experimental Design and Measurement Validity (4 hours) · Deep | [Module overview](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md) |
| 27.1 | Design · Hypothesis formulation and falsifiability | [01 · Before observing outcomes](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#01-before-observing-outcomes) |
| 27.2 | Design · baselines and equal tuning effort | [01 · Before observing outcomes](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#01-before-observing-outcomes) |
| 27.3 | Design · ablation design | [01 · Before observing outcomes](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#01-before-observing-outcomes) |
| 27.4 | Design · paired comparison and paired significance tests | [02 · Paired comparisons](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#02-paired-comparisons) |
| 27.5 | Design · effect size and statistical power | [02 · Paired comparisons](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#02-paired-comparisons) |
| 27.6 | Design · multiple comparisons and false discovery rate | [03 · Families of claims](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#03-families-of-claims) |
| 27.7 | Design · pre-specifying the analysis | [01 · Before observing outcomes](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#01-before-observing-outcomes) |
| 27.8 | Design · seed and ordering effects. | [05 · Reproducibility](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#05-reproducibility) |
| 28.1 | Validity and measurement · Construct validity, namely whether the metric measures the claim | [04 · Measurement validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#04-measurement-validity) |
| 28.2 | Validity and measurement · label noise | [04 · Measurement validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#04-measurement-validity) |
| 28.3 | Validity and measurement · annotation protocols | [04 · Measurement validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#04-measurement-validity) |
| 28.4 | Validity and measurement · inter-rater agreement, Cohen's kappa and Fleiss' kappa | [04 · Measurement validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#04-measurement-validity) |
| 28.5 | Validity and measurement · validating an automated judge against human labels | [04 · Measurement validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#04-measurement-validity) |
| 28.6 | Validity and measurement · reproducibility, configuration logging and environment capture. | [05 · Reproducibility](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#05-reproducibility) |
| 29.1 | Practical · An experiment harness with seed control, configuration logging and result capture | [Required · P1](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#practice-and-verification) |
| 29.2 | Practical · a paired significance test between two systems | [Required · P2](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#practice-and-verification) |
| 29.3 | Practical · Cohen's kappa computed from two annotators' labels on the same items. | [Required · P3](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#practice-and-verification) |

## Module 07

**Causal Inference and Mediation** · Part III · Deep

| Source | Requirement | Map location |
|---|---|---|
| 31 | Module 7 — Causal Inference and Mediation (4 hours) · Deep | [Module overview](../textbook/07-causal-inference-and-mediation/00-module-map.md) |
| 32.1 | Topics · Association, intervention and counterfactual | [01 · Causal models](../textbook/07-causal-inference-and-mediation/00-module-map.md#01-causal-models) |
| 32.2 | Topics · structural causal models | [01 · Causal models](../textbook/07-causal-inference-and-mediation/00-module-map.md#01-causal-models) |
| 32.3 | Topics · graphs, interventions and the do-operator | [01 · Causal models](../textbook/07-causal-inference-and-mediation/00-module-map.md#01-causal-models) |
| 32.4 | Topics · confounding | [02 · Paths and selection](../textbook/07-causal-inference-and-mediation/00-module-map.md#02-paths-and-selection) |
| 32.5 | Topics · the backdoor and frontdoor criteria | [03 · Identification](../textbook/07-causal-inference-and-mediation/00-module-map.md#03-identification) |
| 32.6 | Topics · adjustment formulas | [03 · Identification](../textbook/07-causal-inference-and-mediation/00-module-map.md#03-identification) |
| 32.7 | Topics · d-separation as a tool for choosing an adjustment set | [03 · Identification](../textbook/07-causal-inference-and-mediation/00-module-map.md#03-identification) |
| 32.8 | Topics · colliders and selection bias | [02 · Paths and selection](../textbook/07-causal-inference-and-mediation/00-module-map.md#02-paths-and-selection) |
| 32.9 | Topics · Simpson's paradox | [02 · Paths and selection](../textbook/07-causal-inference-and-mediation/00-module-map.md#02-paths-and-selection) |
| 32.10 | Topics · randomized and controlled intervention | [01 · Causal models](../textbook/07-causal-inference-and-mediation/00-module-map.md#01-causal-models) |
| 32.11 | Topics · mediation analysis | [05 · Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#05-mediation-and-limits) |
| 32.12 | Topics · direct, indirect and total effects | [05 · Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#05-mediation-and-limits) |
| 32.13 | Topics · instrumental variables | [04 · Alternative strategies](../textbook/07-causal-inference-and-mediation/00-module-map.md#04-alternative-strategies) |
| 32.14 | Topics · propensity scores and matching | [04 · Alternative strategies](../textbook/07-causal-inference-and-mediation/00-module-map.md#04-alternative-strategies) |
| 32.15 | Topics · limits of causal discovery from observational data. | [05 · Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#05-mediation-and-limits) |
| 33.1 | Practical · A simulated confounded dataset in which naive regression recovers the wrong effect and backdoor adjustment recovers the correct one | [Required · P1](../textbook/07-causal-inference-and-mediation/00-module-map.md#practice-and-verification) |
| 33.2 | Practical · a collider simulation showing dependence induced by conditioning | [Required · P2](../textbook/07-causal-inference-and-mediation/00-module-map.md#practice-and-verification) |
| 33.3 | Practical · a mediation simulation separating direct from indirect effect. | [Required · P3](../textbook/07-causal-inference-and-mediation/00-module-map.md#practice-and-verification) |

## Module 08

**Distribution Shift and Robustness** · Part III · Deep

| Source | Requirement | Map location |
|---|---|---|
| 34 | Module 8 — Distribution Shift and Robustness (4 hours) · Deep | [Module overview](../textbook/08-distribution-shift-and-robustness/00-module-map.md) |
| 35.1 | Topics · Covariate shift, label shift and concept drift | [01 · Types of change](../textbook/08-distribution-shift-and-robustness/00-module-map.md#01-types-of-change) |
| 35.2 | Topics · importance weighting and the variance of weighted estimators | [02 · Correcting a mismatch](../textbook/08-distribution-shift-and-robustness/00-module-map.md#02-correcting-a-mismatch) |
| 35.3 | Topics · density-ratio estimation | [02 · Correcting a mismatch](../textbook/08-distribution-shift-and-robustness/00-module-map.md#02-correcting-a-mismatch) |
| 35.4 | Topics · domain adaptation and the divergence-based bound | [02 · Correcting a mismatch](../textbook/08-distribution-shift-and-robustness/00-module-map.md#02-correcting-a-mismatch) |
| 35.5 | Topics · out-of-distribution detection | [03 · Detecting failures](../textbook/08-distribution-shift-and-robustness/00-module-map.md#03-detecting-failures) |
| 35.6 | Topics · spurious correlation and shortcut learning | [03 · Detecting failures](../textbook/08-distribution-shift-and-robustness/00-module-map.md#03-detecting-failures) |
| 35.7 | Topics · distributionally robust optimization | [04 · Robust objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#04-robust-objectives) |
| 35.8 | Topics · group distributional robustness | [04 · Robust objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#04-robust-objectives) |
| 35.9 | Topics · adversarial perturbation as constrained optimization | [04 · Robust objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#04-robust-objectives) |
| 35.10 | Topics · robust risk and the accuracy–robustness trade-off | [04 · Robust objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#04-robust-objectives) |
| 35.11 | Topics · data poisoning and backdoor attacks. | [05 · Training-data risks](../textbook/08-distribution-shift-and-robustness/00-module-map.md#05-training-data-risks) |
| 36.1 | Practical · Training under one distribution and evaluating under a shifted one | [Required · P1](../textbook/08-distribution-shift-and-robustness/00-module-map.md#practice-and-verification) |
| 36.2 | Practical · correction by importance weighting | [Required · P2](../textbook/08-distribution-shift-and-robustness/00-module-map.md#practice-and-verification) |
| 36.3 | Practical · an L∞-bounded perturbation of a linear classifier with the resulting accuracy drop measured. | [Required · P3](../textbook/08-distribution-shift-and-robustness/00-module-map.md#practice-and-verification) |

## Module 09

**Kernel Methods and Support Vector Machines** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 38 | Module 9 — Kernel Methods and Support Vector Machines (4 hours) · Working knowledge | [Module overview](../textbook/09-kernel-methods-and-svm/00-module-map.md) |
| 39.1 | Topics · Margin and the maximum-margin principle | [01 · Separating observations](../textbook/09-kernel-methods-and-svm/00-module-map.md#01-separating-observations) |
| 39.2 | Topics · the hard-margin primal and its dual | [02 · Primal and dual views](../textbook/09-kernel-methods-and-svm/00-module-map.md#02-primal-and-dual-views) |
| 39.3 | Topics · support vectors, sparsity and complementary slackness | [02 · Primal and dual views](../textbook/09-kernel-methods-and-svm/00-module-map.md#02-primal-and-dual-views) |
| 39.4 | Topics · slack variables, the soft margin and the penalty parameter C | [01 · Separating observations](../textbook/09-kernel-methods-and-svm/00-module-map.md#01-separating-observations) |
| 39.5 | Topics · feature maps and nonlinear boundaries | [03 · Kernels](../textbook/09-kernel-methods-and-svm/00-module-map.md#03-kernels) |
| 39.6 | Topics · the kernel trick | [03 · Kernels](../textbook/09-kernel-methods-and-svm/00-module-map.md#03-kernels) |
| 39.7 | Topics · Mercer's condition | [03 · Kernels](../textbook/09-kernel-methods-and-svm/00-module-map.md#03-kernels) |
| 39.8 | Topics · polynomial and radial basis function kernels | [03 · Kernels](../textbook/09-kernel-methods-and-svm/00-module-map.md#03-kernels) |
| 39.9 | Topics · kernel ridge regression. | [04 · Kernel ridge](../textbook/09-kernel-methods-and-svm/00-module-map.md#04-kernel-ridge) |
| 40.1 | Practical · Support vector classification through scikit-learn, inspecting dual coefficients, support vectors and the effect of C and kernel width. No implementation from scratch. | [Required · P1](../textbook/09-kernel-methods-and-svm/00-module-map.md#practice-and-verification) |

## Module 10

**Trees and Ensembles** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 41 | Module 10 — Trees and Ensembles (5 hours) · Working knowledge | [Module overview](../textbook/10-trees-and-ensembles/00-module-map.md) |
| 42.1 | Trees · Tree representation and axis-parallel partitioning | [01 · Splitting a feature space](../textbook/10-trees-and-ensembles/00-module-map.md#01-splitting-a-feature-space) |
| 42.2 | Trees · entropy, information gain, gain ratio and the Gini index | [01 · Splitting a feature space](../textbook/10-trees-and-ensembles/00-module-map.md#01-splitting-a-feature-space) |
| 42.3 | Trees · ID3 and CART | [01 · Splitting a feature space](../textbook/10-trees-and-ensembles/00-module-map.md#01-splitting-a-feature-space) |
| 42.4 | Trees · pruning | [02 · Controlling a tree](../textbook/10-trees-and-ensembles/00-module-map.md#02-controlling-a-tree) |
| 42.5 | Trees · continuous attributes and missing values | [02 · Controlling a tree](../textbook/10-trees-and-ensembles/00-module-map.md#02-controlling-a-tree) |
| 42.6 | Trees · regression trees | [02 · Controlling a tree](../textbook/10-trees-and-ensembles/00-module-map.md#02-controlling-a-tree) |
| 42.7 | Trees · interpretability and instability. | [02 · Controlling a tree](../textbook/10-trees-and-ensembles/00-module-map.md#02-controlling-a-tree) |
| 43.1 | Ensembles · Bagging and the bootstrap | [03 · Averaging trees](../textbook/10-trees-and-ensembles/00-module-map.md#03-averaging-trees) |
| 43.2 | Ensembles · out-of-bag error | [03 · Averaging trees](../textbook/10-trees-and-ensembles/00-module-map.md#03-averaging-trees) |
| 43.3 | Ensembles · variance reduction by averaging and the pairwise-correlation limit | [03 · Averaging trees](../textbook/10-trees-and-ensembles/00-module-map.md#03-averaging-trees) |
| 43.4 | Ensembles · random forests and random feature subsets | [03 · Averaging trees](../textbook/10-trees-and-ensembles/00-module-map.md#03-averaging-trees) |
| 43.5 | Ensembles · variable importance by impurity and by permutation | [03 · Averaging trees](../textbook/10-trees-and-ensembles/00-module-map.md#03-averaging-trees) |
| 43.6 | Ensembles · AdaBoost as stagewise additive modelling | [04 · Sequential correction](../textbook/10-trees-and-ensembles/00-module-map.md#04-sequential-correction) |
| 43.7 | Ensembles · gradient boosting as functional gradient descent | [04 · Sequential correction](../textbook/10-trees-and-ensembles/00-module-map.md#04-sequential-correction) |
| 43.8 | Ensembles · the XGBoost objective, split gain and shrinkage | [04 · Sequential correction](../textbook/10-trees-and-ensembles/00-module-map.md#04-sequential-correction) |
| 43.9 | Ensembles · practical tuning | [04 · Sequential correction](../textbook/10-trees-and-ensembles/00-module-map.md#04-sequential-correction) |
| 43.10 | Ensembles · stacking. | [05 · Combining predictions](../textbook/10-trees-and-ensembles/00-module-map.md#05-combining-predictions) |
| 44.1 | Practical · CART implemented from scratch | [Required · P1](../textbook/10-trees-and-ensembles/00-module-map.md#practice-and-verification) |
| 44.2 | Practical · gradient boosting for squared loss implemented from scratch | [Required · P2](../textbook/10-trees-and-ensembles/00-module-map.md#practice-and-verification) |
| 44.3 | Practical · both benchmarked against scikit-learn and XGBoost on one tabular dataset | [Required · P3](../textbook/10-trees-and-ensembles/00-module-map.md#practice-and-verification) |
| 44.4 | Practical · impurity importance compared with permutation importance. | [Required · P4](../textbook/10-trees-and-ensembles/00-module-map.md#practice-and-verification) |

## Module 11

**Probabilistic Models and Latent Variables** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 45 | Module 11 — Probabilistic Models and Latent Variables (5 hours) · Working knowledge | [Module overview](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) |
| 46.1 | Topics · Bayes' rule in estimation | [01 · Updating beliefs](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#01-updating-beliefs) |
| 46.2 | Topics · conjugate priors and sequential updating | [01 · Updating beliefs](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#01-updating-beliefs) |
| 46.3 | Topics · Bayesian linear regression and the predictive distribution | [01 · Updating beliefs](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#01-updating-beliefs) |
| 46.4 | Topics · the Laplace approximation | [01 · Updating beliefs](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#01-updating-beliefs) |
| 46.5 | Topics · Naïve Bayes, multinomial and Bernoulli event models, and Laplace smoothing as a Dirichlet prior | [02 · Conditional independence](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#02-conditional-independence) |
| 46.6 | Topics · latent variable models | [03 · Hidden membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#03-hidden-membership) |
| 46.7 | Topics · mixture distributions | [03 · Hidden membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#03-hidden-membership) |
| 46.8 | Topics · Gaussian mixture models and soft assignment | [03 · Hidden membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#03-hidden-membership) |
| 46.9 | Topics · expectation-maximization derived from the evidence lower bound | [04 · What the updates optimize](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#04-what-the-updates-optimize) |
| 46.10 | Topics · monotonic convergence and local optima | [04 · What the updates optimize](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#04-what-the-updates-optimize) |
| 46.11 | Topics · variational inference and the mean-field approximation. | [05 · Approximate inference](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#05-approximate-inference) |
| 47.1 | Practical · Gaussian mixture EM implemented from scratch, with the evidence lower bound plotted per iteration | [Required · P1](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#practice-and-verification) |
| 47.2 | Practical · a multinomial Naïve Bayes text classifier. | [Required · P2](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#practice-and-verification) |

## Module 12

**Dimensionality Reduction and Representation Analysis** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 48 | Module 12 — Dimensionality Reduction and Representation Analysis (4 hours) · Working knowledge | [Module overview](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) |
| 49.1 | Topics · Principal component analysis as variance maximization and as the singular value decomposition of centred data | [01 · Principal directions](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#01-principal-directions) |
| 49.2 | Topics · component selection | [01 · Principal directions](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#01-principal-directions) |
| 49.3 | Topics · whitening | [02 · Changing the representation](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#02-changing-the-representation) |
| 49.4 | Topics · probabilistic PCA | [02 · Changing the representation](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#02-changing-the-representation) |
| 49.5 | Topics · kernel PCA | [02 · Changing the representation](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#02-changing-the-representation) |
| 49.6 | Topics · the Johnson–Lindenstrauss lemma and random projections | [03 · Distance under compression](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#03-distance-under-compression) |
| 49.7 | Topics · matrix factorization | [01 · Principal directions](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#01-principal-directions) |
| 49.8 | Topics · distance and cosine similarity in high dimensions | [03 · Distance under compression](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#03-distance-under-compression) |
| 49.9 | Topics · t-SNE and UMAP, and the limits of their embeddings | [04 · Reading a plot](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#04-reading-a-plot) |
| 49.10 | Topics · geometric analysis of learned representations. | [04 · Reading a plot](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#04-reading-a-plot) |
| 50.1 | Practical · Principal component analysis by eigendecomposition and by singular value decomposition, verified to agree | [Required · P1](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#practice-and-verification) |
| 50.2 | Practical · a Johnson–Lindenstrauss distance-preservation experiment | [Required · P2](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#practice-and-verification) |
| 50.3 | Practical · t-SNE and UMAP through libraries, for comparison only. | [Required · P3](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#practice-and-verification) |

## Module 13

**Clustering** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 51 | Module 13 — Clustering (2 hours) · Working knowledge | [Module overview](../textbook/13-clustering/00-module-map.md) |
| 52.1 | Topics · k-means, its loss and alternating minimization | [01 · Centroid groups](../textbook/13-clustering/00-module-map.md#01-centroid-groups) |
| 52.2 | Topics · initialization and k-means++ | [01 · Centroid groups](../textbook/13-clustering/00-module-map.md#01-centroid-groups) |
| 52.3 | Topics · hierarchical agglomerative clustering and linkage | [02 · Other definitions of a cluster](../textbook/13-clustering/00-module-map.md#02-other-definitions-of-a-cluster) |
| 52.4 | Topics · DBSCAN | [02 · Other definitions of a cluster](../textbook/13-clustering/00-module-map.md#02-other-definitions-of-a-cluster) |
| 52.5 | Topics · spectral clustering and the graph Laplacian in outline | [03 · Graph structure](../textbook/13-clustering/00-module-map.md#03-graph-structure) |
| 52.6 | Topics · the silhouette and stability-based selection of k. | [04 · Assessing a partition](../textbook/13-clustering/00-module-map.md#04-assessing-a-partition) |
| 53.1 | Practical · k-means implemented from scratch | [Required · P1](../textbook/13-clustering/00-module-map.md#practice-and-verification) |
| 53.2 | Practical · the leading eigenvectors of a graph Laplacian computed on a small similarity graph | [Required · P2](../textbook/13-clustering/00-module-map.md#practice-and-verification) |
| 53.3 | Practical · DBSCAN, linkage and spectral clustering through scikit-learn. | [Required · P3](../textbook/13-clustering/00-module-map.md#practice-and-verification) |

## Module 14

**Statistical Learning Theory** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 55 | Module 14 — Statistical Learning Theory (3 hours) · Recognize | [Module overview](../textbook/14-statistical-learning-theory/00-module-map.md) |
| 56.1 | Topics · Empirical and true risk | [01 · What a guarantee says](../textbook/14-statistical-learning-theory/00-module-map.md#01-what-a-guarantee-says) |
| 56.2 | Topics · PAC and agnostic PAC learnability | [01 · What a guarantee says](../textbook/14-statistical-learning-theory/00-module-map.md#01-what-a-guarantee-says) |
| 56.3 | Topics · sample complexity | [01 · What a guarantee says](../textbook/14-statistical-learning-theory/00-module-map.md#01-what-a-guarantee-says) |
| 56.4 | Topics · uniform convergence | [02 · Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#02-controlling-a-class) |
| 56.5 | Topics · shattering and VC dimension | [02 · Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#02-controlling-a-class) |
| 56.6 | Topics · the bias–complexity trade-off | [02 · Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#02-controlling-a-class) |
| 56.7 | Topics · Rademacher complexity | [02 · Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#02-controlling-a-class) |
| 56.8 | Topics · margin-based bounds | [03 · Controlling a predictor or procedure](../textbook/14-statistical-learning-theory/00-module-map.md#03-controlling-a-predictor-or-procedure) |
| 56.9 | Topics · algorithmic stability | [03 · Controlling a predictor or procedure](../textbook/14-statistical-learning-theory/00-module-map.md#03-controlling-a-predictor-or-procedure) |
| 56.10 | Topics · the no-free-lunch theorem | [04 · Limits and apparent exceptions](../textbook/14-statistical-learning-theory/00-module-map.md#04-limits-and-apparent-exceptions) |
| 56.11 | Topics · double descent, benign overfitting and the limits of uniform convergence. | [04 · Limits and apparent exceptions](../textbook/14-statistical-learning-theory/00-module-map.md#04-limits-and-apparent-exceptions) |
| 57.1 | Practical · None. Optionally, an empirical estimate of Rademacher complexity by fitting random labels. | [Practical status](../textbook/14-statistical-learning-theory/00-module-map.md#practice-and-verification) |

## Module 15

**Probabilistic Graphical Models** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 58 | Module 15 — Probabilistic Graphical Models (2 hours) · Recognize | [Module overview](../textbook/15-probabilistic-graphical-models/00-module-map.md) |
| 59.1 | Topics · Bayesian networks and factorization over parents | [01 · Directed structure](../textbook/15-probabilistic-graphical-models/00-module-map.md#01-directed-structure) |
| 59.2 | Topics · conditional independence | [01 · Directed structure](../textbook/15-probabilistic-graphical-models/00-module-map.md#01-directed-structure) |
| 59.3 | Topics · the Markov blanket | [01 · Directed structure](../textbook/15-probabilistic-graphical-models/00-module-map.md#01-directed-structure) |
| 59.4 | Topics · Markov random fields, cliques and potential functions | [02 · Alternative representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#02-alternative-representations) |
| 59.5 | Topics · moralization | [02 · Alternative representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#02-alternative-representations) |
| 59.6 | Topics · factor graphs | [02 · Alternative representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#02-alternative-representations) |
| 59.7 | Topics · the sum-product and max-sum algorithms in outline | [03 · Messages](../textbook/15-probabilistic-graphical-models/00-module-map.md#03-messages) |
| 59.8 | Topics · hidden Markov models, the forward–backward algorithm and the Viterbi algorithm. | [04 · Sequences](../textbook/15-probabilistic-graphical-models/00-module-map.md#04-sequences) |
| 60.1 | Practical · Optional, for course examination: the forward–backward and Viterbi algorithms for a small hidden Markov model, verified against brute-force enumeration. | [Practical status](../textbook/15-probabilistic-graphical-models/00-module-map.md#practice-and-verification) |

## Module 16

**Learning Beyond Full Supervision** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 61 | Module 16 — Learning Beyond Full Supervision (1 hour) · Recognize | [Module overview](../textbook/16-learning-beyond-full-supervision/00-module-map.md) |
| 62.1 | Topics · Semi-supervised learning and the smoothness, cluster and manifold assumptions | [01 · Using unlabelled examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#01-using-unlabelled-examples) |
| 62.2 | Topics · self-training and pseudo-labelling | [01 · Using unlabelled examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#01-using-unlabelled-examples) |
| 62.3 | Topics · graph-based label propagation | [01 · Using unlabelled examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#01-using-unlabelled-examples) |
| 62.4 | Topics · active learning and query strategies | [02 · Choosing labels](../textbook/16-learning-beyond-full-supervision/00-module-map.md#02-choosing-labels) |
| 62.5 | Topics · transfer learning and fine-tuning | [03 · Sharing supervision](../textbook/16-learning-beyond-full-supervision/00-module-map.md#03-sharing-supervision) |
| 62.6 | Topics · multi-task learning | [03 · Sharing supervision](../textbook/16-learning-beyond-full-supervision/00-module-map.md#03-sharing-supervision) |
| 62.7 | Topics · self-supervised objectives constructed from unlabelled data. | [04 · Creating a signal from data](../textbook/16-learning-beyond-full-supervision/00-module-map.md#04-creating-a-signal-from-data) |
| 63.1 | Practical · None. | [Practical status](../textbook/16-learning-beyond-full-supervision/00-module-map.md#practice-and-verification) |

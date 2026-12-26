# Syllabus coverage

[Original syllabus](syllabus-source.md) · [Canonical syllabus](syllabus.md) · [Roadmap](course-roadmap.md) · [Module index](module-index.md) · [Progress](../progress.md)

Read the first column as the original file’s line number and, after a dot, the clause number within that line. Each semicolon separates clauses. Each row preserves the original clause, including lists of related topics. Module 1 uses its existing subchapter numbers. In Modules 2–16, §3.2 means the second subchapter of chapter 3 within that module. Follow each link to its precise topic or practical. Multiple links on one row divide a compound requirement. P numbers identify practical tasks within a module. Optional tasks remain optional. These are teaching commitments. Check the tracker for completed work.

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
| 11.1 | Topics · Learning as function estimation | [§1.1 What counts as learning?](../textbook/02-generalization-and-model-fitting/00-module-map.md#11-learning-as-function-estimation) |
| 11.2 | Topics · the supervised and unsupervised settings | [§1.2 What counts as learning?](../textbook/02-generalization-and-model-fitting/00-module-map.md#12-supervised-and-unsupervised-settings) |
| 11.3 | Topics · hypothesis space and inductive bias | [§2.1 What the observations leave open](../textbook/02-generalization-and-model-fitting/00-module-map.md#21-hypothesis-space-and-inductive-bias) |
| 11.4 | Topics · concept learning, version spaces and candidate elimination, as course background | [§2.2 What the observations leave open](../textbook/02-generalization-and-model-fitting/00-module-map.md#22-concept-learning-version-spaces-and-candidate-elimination-as-course-background) |
| 11.5 | Topics · empirical risk minimization | [§3.2 Fit and selection](../textbook/02-generalization-and-model-fitting/00-module-map.md#32-empirical-risk-minimization) |
| 11.6 | Topics · loss functions and their properties | [§3.1 Fit and selection](../textbook/02-generalization-and-model-fitting/00-module-map.md#31-loss-functions-and-their-properties) |
| 11.7 | Topics · training, validation and test discipline | [§3.3 Fit and selection](../textbook/02-generalization-and-model-fitting/00-module-map.md#33-training-validation-and-test-discipline) |
| 11.8 | Topics · overfitting and underfitting | [§4.1 Why training error can mislead](../textbook/02-generalization-and-model-fitting/00-module-map.md#41-overfitting-and-underfitting) |
| 11.9 | Topics · capacity and complexity | [§4.2 Why training error can mislead](../textbook/02-generalization-and-model-fitting/00-module-map.md#42-capacity-and-complexity) |
| 11.10 | Topics · the bias–variance decomposition | [§4.3 Why training error can mislead](../textbook/02-generalization-and-model-fitting/00-module-map.md#43-biasvariance-decomposition) |
| 11.11 | Topics · regularization | [§5.1 Controlling complexity](../textbook/02-generalization-and-model-fitting/00-module-map.md#51-regularization) |
| 11.12 | Topics · structural risk minimization | [§5.2 Controlling complexity](../textbook/02-generalization-and-model-fitting/00-module-map.md#52-structural-risk-minimization) |
| 11.13 | Topics · the no-free-lunch theorem | [§6.1 Limits of the argument](../textbook/02-generalization-and-model-fitting/00-module-map.md#61-no-free-lunch-theorem) |
| 11.14 | Topics · discriminative and generative formulations | [§1.3 What counts as learning?](../textbook/02-generalization-and-model-fitting/00-module-map.md#13-discriminative-and-generative-formulations) |
| 11.15 | Topics · double descent. | [§6.2 Limits of the argument](../textbook/02-generalization-and-model-fitting/00-module-map.md#62-double-descent) |
| 12.1 | Practical · Bias–variance curves estimated by resampling | [Required · P1 Repeated fits](../textbook/02-generalization-and-model-fitting/00-module-map.md#p1-repeated-fits) |
| 12.2 | Practical · a learning curve over training-set size | [Required · P2 Learning curve](../textbook/02-generalization-and-model-fitting/00-module-map.md#p2-learning-curve) |
| 12.3 | Practical · a regularization sweep spanning underfitting to overfitting. | [Required · P3 Penalty sweep](../textbook/02-generalization-and-model-fitting/00-module-map.md#p3-penalty-sweep) |

## Module 03

**Linear and Logistic Models** · Part I · Deep

| Source | Requirement | Map location |
|---|---|---|
| 13 | Module 3 — Linear and Logistic Models (4 hours) · Deep | [Module overview](../textbook/03-linear-and-logistic-models/00-module-map.md) |
| 14.1 | Topics · Linear basis function models | [§1.1 From features to fitted values](../textbook/03-linear-and-logistic-models/00-module-map.md#11-linear-basis-function-models) |
| 14.2 | Topics · least squares as maximum likelihood under Gaussian noise | [§1.2 From features to fitted values](../textbook/03-linear-and-logistic-models/00-module-map.md#12-least-squares-as-maximum-likelihood-under-gaussian-noise) |
| 14.3 | Topics · the normal equations and their projection geometry | [§1.3 From features to fitted values](../textbook/03-linear-and-logistic-models/00-module-map.md#13-normal-equations-and-their-projection-geometry) |
| 14.4 | Topics · rank deficiency and the pseudo-inverse | [§1.4 From features to fitted values](../textbook/03-linear-and-logistic-models/00-module-map.md#14-rank-deficiency-and-the-pseudo-inverse) |
| 14.5 | Topics · ridge regression, the Lasso and elastic net | [§2.1 Penalties and sparsity](../textbook/03-linear-and-logistic-models/00-module-map.md#21-ridge-regression-the-lasso-and-elastic-net) |
| 14.6 | Topics · sparsity | [§2.2 Penalties and sparsity](../textbook/03-linear-and-logistic-models/00-module-map.md#22-sparsity) |
| 14.7 | Topics · logistic regression, its likelihood, gradient and Hessian | [§3.1 Binary probability models](../textbook/03-linear-and-logistic-models/00-module-map.md#31-logistic-regression-and-likelihood) · [§3.2 Binary probability models](../textbook/03-linear-and-logistic-models/00-module-map.md#32-gradient-and-hessian) |
| 14.8 | Topics · iteratively reweighted least squares | [§4.1 Iterative fitting and multiple classes](../textbook/03-linear-and-logistic-models/00-module-map.md#41-iteratively-reweighted-least-squares) |
| 14.9 | Topics · softmax regression for K classes | [§4.2 Iterative fitting and multiple classes](../textbook/03-linear-and-logistic-models/00-module-map.md#42-softmax-regression-for-k-classes) |
| 14.10 | Topics · linear probes fitted on learned representations | [§6.1 Linear probes](../textbook/03-linear-and-logistic-models/00-module-map.md#61-linear-probes-fitted-on-learned-representations) |
| 14.11 | Topics · generative and discriminative estimation and their sample complexity | [§5.1 Learning assumptions and decisions](../textbook/03-linear-and-logistic-models/00-module-map.md#51-generative-and-discriminative-estimation-and-their-sample-complexity) |
| 14.12 | Topics · class imbalance, thresholding and cost-sensitive loss. | [§5.2 Learning assumptions and decisions](../textbook/03-linear-and-logistic-models/00-module-map.md#52-class-imbalance-thresholding-and-cost-sensitive-loss) |
| 15.1 | Practical · Ridge regression | [Required · P1 Quadratic penalty](../textbook/03-linear-and-logistic-models/00-module-map.md#p1-quadratic-penalty) |
| 15.2 | Practical · the Lasso by coordinate descent | [Required · P2 Sparse updates](../textbook/03-linear-and-logistic-models/00-module-map.md#p2-sparse-updates) |
| 15.3 | Practical · logistic regression by gradient descent | [Required · P3 Logistic fitting](../textbook/03-linear-and-logistic-models/00-module-map.md#p3-logistic-fitting) |
| 15.4 | Practical · a linear probe fitted on pre-computed embeddings. | [Required · P4 Frozen representation probe](../textbook/03-linear-and-logistic-models/00-module-map.md#p4-frozen-representation-probe) |

## Module 04

**Performance Estimation and Metrics** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 17 | Module 4 — Performance Estimation and Metrics (4 hours) · Deep | [Module overview](../textbook/04-performance-estimation-and-metrics/00-module-map.md) |
| 18.1 | Estimation · Hold-out estimation and the variance of its estimate | [§1.1 What is being estimated?](../textbook/04-performance-estimation-and-metrics/00-module-map.md#11-hold-out-estimation-and-the-variance-of-its-estimate) |
| 18.2 | Estimation · k-fold and leave-one-out cross-validation | [§2.1 Designing folds](../textbook/04-performance-estimation-and-metrics/00-module-map.md#21-k-fold-and-leave-one-out-cross-validation) |
| 18.3 | Estimation · the choice of k | [§2.2 Designing folds](../textbook/04-performance-estimation-and-metrics/00-module-map.md#22-choice-of-k) |
| 18.4 | Estimation · stratification | [§2.3 Designing folds](../textbook/04-performance-estimation-and-metrics/00-module-map.md#23-stratification) |
| 18.5 | Estimation · repeated and nested cross-validation | [§3.4 Selection inside evaluation](../textbook/04-performance-estimation-and-metrics/00-module-map.md#34-repeated-and-nested-cross-validation) |
| 18.6 | Estimation · cross-validation for model selection and hyperparameter search | [§3.2 Selection inside evaluation](../textbook/04-performance-estimation-and-metrics/00-module-map.md#32-cross-validation-for-model-selection-and-hyperparameter-search) |
| 18.7 | Estimation · data leakage, group structure and temporal ordering | [§1.2 What is being estimated?](../textbook/04-performance-estimation-and-metrics/00-module-map.md#12-data-leakage-group-structure-and-temporal-ordering) |
| 18.8 | Estimation · benchmark contamination | [§1.3 What is being estimated?](../textbook/04-performance-estimation-and-metrics/00-module-map.md#13-benchmark-contamination) |
| 18.9 | Estimation · selection versus estimation | [§3.1 Selection inside evaluation](../textbook/04-performance-estimation-and-metrics/00-module-map.md#31-selection-versus-estimation) |
| 18.10 | Estimation · selection bias from a reused validation set. | [§3.3 Selection inside evaluation](../textbook/04-performance-estimation-and-metrics/00-module-map.md#33-selection-bias-from-a-reused-validation-set) |
| 19.1 | Metrics · Accuracy under class imbalance | [§4.2 Class decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#42-accuracy-under-class-imbalance) |
| 19.2 | Metrics · precision, recall and the F measures | [§4.3 Class decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#43-precision-recall-and-the-f-measures) |
| 19.3 | Metrics · ROC and precision–recall curves | [§4.4 Class decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#44-roc-and-precisionrecall-curves) |
| 19.4 | Metrics · AUC and its interpretation | [§4.5 Class decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#45-auc-and-its-interpretation) |
| 19.5 | Metrics · confusion-matrix measures | [§4.1 Class decisions and rankings](../textbook/04-performance-estimation-and-metrics/00-module-map.md#41-confusion-matrix-measures) |
| 19.6 | Metrics · proper scoring rules | [§5.1 Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#51-proper-scoring-rules) |
| 19.7 | Metrics · log loss and the Brier score | [§5.2 Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#52-log-loss-and-the-brier-score) |
| 19.8 | Metrics · the calibration–refinement decomposition | [§5.3 Probability forecasts](../textbook/04-performance-estimation-and-metrics/00-module-map.md#53-calibrationrefinement-decomposition) |
| 19.9 | Metrics · regression metrics and outlier sensitivity. | [§6.1 Continuous outcomes](../textbook/04-performance-estimation-and-metrics/00-module-map.md#61-regression-metrics-and-outlier-sensitivity) |
| 20.1 | Practical · k-fold and nested cross-validation implemented directly | [Required · P1 Direct fold construction](../textbook/04-performance-estimation-and-metrics/00-module-map.md#p1-direct-fold-construction) |
| 20.2 | Practical · ROC and precision–recall curves computed from raw scores | [Required · P2 Ranking from raw scores](../textbook/04-performance-estimation-and-metrics/00-module-map.md#p2-ranking-from-raw-scores) |
| 20.3 | Practical · a worked case in which leakage inflates reported accuracy. | [Required · P3 Leakage demonstration](../textbook/04-performance-estimation-and-metrics/00-module-map.md#p3-leakage-demonstration) |

## Module 05

**Uncertainty, Calibration and Conformal Prediction** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 21 | Module 5 — Uncertainty, Calibration and Conformal Prediction (4 hours) · Deep | [Module overview](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) |
| 22.1 | Uncertainty in a measured quantity · Sampling error in an estimated proportion | [§1.1 A measured proportion](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#11-sampling-error-in-an-estimated-proportion) |
| 22.2 | Uncertainty in a measured quantity · Wald, Wilson and Clopper–Pearson intervals | [§1.2 A measured proportion](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#12-wald-and-wilson-intervals) · [§1.3 A measured proportion](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#13-clopperpearson-intervals) |
| 22.3 | Uncertainty in a measured quantity · bootstrap confidence intervals | [§2.2 Which units vary?](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#22-bootstrap-confidence-intervals) |
| 22.4 | Uncertainty in a measured quantity · variance across random seeds, prompts and orderings | [§2.1 Which units vary?](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#21-variance-across-random-seeds-prompts-and-orderings) |
| 22.5 | Uncertainty in a measured quantity · reporting a rate with its interval. | [§1.4 A measured proportion](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#14-reporting-a-rate-with-its-interval) |
| 23.1 | Calibration · Calibration as distinct from accuracy | [§3.1 Reliability and its measurement](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#31-calibration-as-distinct-from-accuracy) |
| 23.2 | Calibration · reliability diagrams | [§3.2 Reliability and its measurement](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#32-reliability-diagrams) |
| 23.3 | Calibration · expected calibration error and binning artefacts | [§3.3 Reliability and its measurement](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#33-expected-calibration-error-and-binning-artefacts) |
| 23.4 | Calibration · Platt scaling, isotonic regression and temperature scaling. | [§4.1 Recalibration](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#41-platt-scaling-and-isotonic-regression) · [§4.2 Recalibration](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#42-temperature-scaling) |
| 24.1 | Conformal prediction · Exchangeability and distribution-free marginal coverage | [§5.1 Prediction sets and ranks](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#51-exchangeability-and-distribution-free-marginal-coverage) |
| 24.2 | Conformal prediction · the conformal quantile adjustment | [§5.2 Prediction sets and ranks](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#52-conformal-quantile-adjustment) |
| 24.3 | Conformal prediction · split and full conformal prediction | [§5.3 Prediction sets and ranks](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#53-split-and-full-conformal-prediction) |
| 24.4 | Conformal prediction · adaptive prediction sets | [§6.1 Adapting the output and revisiting assumptions](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#61-adaptive-prediction-sets) |
| 24.5 | Conformal prediction · conformalized quantile regression | [§6.2 Adapting the output and revisiting assumptions](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#62-conformalized-quantile-regression) |
| 24.6 | Conformal prediction · conformal prediction under covariate shift. | [§6.3 Adapting the output and revisiting assumptions](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#63-conformal-prediction-under-covariate-shift) |
| 25.1 | Practical · Wald, Wilson and Clopper–Pearson intervals for an observed success rate | [Required · P1 Three rate intervals](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#p1-three-rate-intervals) |
| 25.2 | Practical · a bootstrap confidence interval | [Required · P2 Resampling units](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#p2-resampling-units) |
| 25.3 | Practical · a reliability diagram before and after temperature scaling | [Required · P3 Temperature study](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#p3-temperature-study) |
| 25.4 | Practical · split conformal prediction with empirical coverage measured against the target level. | [Required · P4 Split conformal coverage](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md#p4-split-conformal-coverage) |

## Module 06

**Experimental Design and Measurement Validity** · Part II · Deep

| Source | Requirement | Map location |
|---|---|---|
| 26 | Module 6 — Experimental Design and Measurement Validity (4 hours) · Deep | [Module overview](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md) |
| 27.1 | Design · Hypothesis formulation and falsifiability | [§1.1 From a claim to a design](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#11-hypothesis-formulation-and-falsifiability) |
| 27.2 | Design · baselines and equal tuning effort | [§1.2 From a claim to a design](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#12-baselines-and-equal-tuning-effort) |
| 27.3 | Design · ablation design | [§1.3 From a claim to a design](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#13-ablation-design) |
| 27.4 | Design · paired comparison and paired significance tests | [§4.1 Paired evidence and power](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#41-paired-comparison-and-paired-significance-tests) |
| 27.5 | Design · effect size and statistical power | [§4.2 Paired evidence and power](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#42-effect-size-and-statistical-power) |
| 27.6 | Design · multiple comparisons and false discovery rate | [§5.1 Multiplicity and reproducibility](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#51-multiple-comparisons-and-false-discovery-rate) |
| 27.7 | Design · pre-specifying the analysis | [§1.4 From a claim to a design](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#14-pre-specifying-the-analysis) |
| 27.8 | Design · seed and ordering effects. | [§5.2 Multiplicity and reproducibility](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#52-seed-and-ordering-effects) |
| 28.1 | Validity and measurement · Construct validity, namely whether the metric measures the claim | [§2.1 Can the measurement support the claim?](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#21-construct-validity-namely-whether-the-metric-measures-the-claim) |
| 28.2 | Validity and measurement · label noise | [§2.2 Can the measurement support the claim?](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#22-label-noise) |
| 28.3 | Validity and measurement · annotation protocols | [§2.3 Can the measurement support the claim?](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#23-annotation-protocols) |
| 28.4 | Validity and measurement · inter-rater agreement, Cohen's kappa and Fleiss' kappa | [§3.1 Agreement and external validation](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#31-inter-rater-agreement-and-cohens-kappa) · [§3.2 Agreement and external validation](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#32-fleiss-kappa) |
| 28.5 | Validity and measurement · validating an automated judge against human labels | [§3.3 Agreement and external validation](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#33-validating-an-automated-judge-against-human-labels) |
| 28.6 | Validity and measurement · reproducibility, configuration logging and environment capture. | [§5.3 Multiplicity and reproducibility](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#53-reproducibility-configuration-logging-and-environment-capture) |
| 29.1 | Practical · An experiment harness with seed control, configuration logging and result capture | [Required · P1 Replayable experiment](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#p1-replayable-experiment) |
| 29.2 | Practical · a paired significance test between two systems | [Required · P2 Matched significance test](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#p2-matched-significance-test) |
| 29.3 | Practical · Cohen's kappa computed from two annotators' labels on the same items. | [Required · P3 Agreement audit](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md#p3-agreement-audit) |

## Module 07

**Causal Inference and Mediation** · Part III · Deep

| Source | Requirement | Map location |
|---|---|---|
| 31 | Module 7 — Causal Inference and Mediation (4 hours) · Deep | [Module overview](../textbook/07-causal-inference-and-mediation/00-module-map.md) |
| 32.1 | Topics · Association, intervention and counterfactual | [§1.3 Three causal questions](../textbook/07-causal-inference-and-mediation/00-module-map.md#13-association-intervention-and-counterfactual) |
| 32.2 | Topics · structural causal models | [§1.1 Three causal questions](../textbook/07-causal-inference-and-mediation/00-module-map.md#11-structural-causal-models) |
| 32.3 | Topics · graphs, interventions and the do-operator | [§1.2 Three causal questions](../textbook/07-causal-inference-and-mediation/00-module-map.md#12-graphs-interventions-and-the-do-operator) |
| 32.4 | Topics · confounding | [§2.1 Open and closed paths](../textbook/07-causal-inference-and-mediation/00-module-map.md#21-confounding) |
| 32.5 | Topics · the backdoor and frontdoor criteria | [§3.2 Identification by design and adjustment](../textbook/07-causal-inference-and-mediation/00-module-map.md#32-backdoor-and-frontdoor-criteria) |
| 32.6 | Topics · adjustment formulas | [§3.3 Identification by design and adjustment](../textbook/07-causal-inference-and-mediation/00-module-map.md#33-adjustment-formulas) |
| 32.7 | Topics · d-separation as a tool for choosing an adjustment set | [§2.3 Open and closed paths](../textbook/07-causal-inference-and-mediation/00-module-map.md#23-d-separation-as-a-tool-for-choosing-an-adjustment-set) |
| 32.8 | Topics · colliders and selection bias | [§2.2 Open and closed paths](../textbook/07-causal-inference-and-mediation/00-module-map.md#22-colliders-and-selection-bias) |
| 32.9 | Topics · Simpson's paradox | [§2.4 Open and closed paths](../textbook/07-causal-inference-and-mediation/00-module-map.md#24-simpsons-paradox) |
| 32.10 | Topics · randomized and controlled intervention | [§3.1 Identification by design and adjustment](../textbook/07-causal-inference-and-mediation/00-module-map.md#31-randomized-and-controlled-intervention) |
| 32.11 | Topics · mediation analysis | [§5.1 Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#51-mediation-analysis) |
| 32.12 | Topics · direct, indirect and total effects | [§5.2 Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#52-direct-indirect-and-total-effects) |
| 32.13 | Topics · instrumental variables | [§4.2 Matching and instruments](../textbook/07-causal-inference-and-mediation/00-module-map.md#42-instrumental-variables) |
| 32.14 | Topics · propensity scores and matching | [§4.1 Matching and instruments](../textbook/07-causal-inference-and-mediation/00-module-map.md#41-propensity-scores-and-matching) |
| 32.15 | Topics · limits of causal discovery from observational data. | [§5.3 Mediation and limits](../textbook/07-causal-inference-and-mediation/00-module-map.md#53-limits-of-causal-discovery-from-observational-data) |
| 33.1 | Practical · A simulated confounded dataset in which naive regression recovers the wrong effect and backdoor adjustment recovers the correct one | [Required · P1 Backdoor recovery](../textbook/07-causal-inference-and-mediation/00-module-map.md#p1-backdoor-recovery) |
| 33.2 | Practical · a collider simulation showing dependence induced by conditioning | [Required · P2 Collider selection](../textbook/07-causal-inference-and-mediation/00-module-map.md#p2-collider-selection) |
| 33.3 | Practical · a mediation simulation separating direct from indirect effect. | [Required · P3 Mediated pathways](../textbook/07-causal-inference-and-mediation/00-module-map.md#p3-mediated-pathways) |

## Module 08

**Distribution Shift and Robustness** · Part III · Deep

| Source | Requirement | Map location |
|---|---|---|
| 34 | Module 8 — Distribution Shift and Robustness (4 hours) · Deep | [Module overview](../textbook/08-distribution-shift-and-robustness/00-module-map.md) |
| 35.1 | Topics · Covariate shift, label shift and concept drift | [§1.1 Which distribution changed?](../textbook/08-distribution-shift-and-robustness/00-module-map.md#11-covariate-shift-and-label-shift) · [§1.2 Which distribution changed?](../textbook/08-distribution-shift-and-robustness/00-module-map.md#12-concept-drift) |
| 35.2 | Topics · importance weighting and the variance of weighted estimators | [§2.1 Correcting the sampling distribution](../textbook/08-distribution-shift-and-robustness/00-module-map.md#21-importance-weighting-and-the-variance-of-weighted-estimators) |
| 35.3 | Topics · density-ratio estimation | [§2.2 Correcting the sampling distribution](../textbook/08-distribution-shift-and-robustness/00-module-map.md#22-density-ratio-estimation) |
| 35.4 | Topics · domain adaptation and the divergence-based bound | [§3.1 Transfer and detection](../textbook/08-distribution-shift-and-robustness/00-module-map.md#31-domain-adaptation-and-the-divergence-based-bound) |
| 35.5 | Topics · out-of-distribution detection | [§3.2 Transfer and detection](../textbook/08-distribution-shift-and-robustness/00-module-map.md#32-out-of-distribution-detection) |
| 35.6 | Topics · spurious correlation and shortcut learning | [§3.3 Transfer and detection](../textbook/08-distribution-shift-and-robustness/00-module-map.md#33-spurious-correlation-and-shortcut-learning) |
| 35.7 | Topics · distributionally robust optimization | [§4.1 Worst-case objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#41-distributionally-robust-optimization) |
| 35.8 | Topics · group distributional robustness | [§4.2 Worst-case objectives](../textbook/08-distribution-shift-and-robustness/00-module-map.md#42-group-distributional-robustness) |
| 35.9 | Topics · adversarial perturbation as constrained optimization | [§5.1 Bounded input changes and training-data failures](../textbook/08-distribution-shift-and-robustness/00-module-map.md#51-adversarial-perturbation-as-constrained-optimization) |
| 35.10 | Topics · robust risk and the accuracy–robustness trade-off | [§5.2 Bounded input changes and training-data failures](../textbook/08-distribution-shift-and-robustness/00-module-map.md#52-robust-risk-and-the-accuracyrobustness-trade-off) |
| 35.11 | Topics · data poisoning and backdoor attacks. | [§5.3 Bounded input changes and training-data failures](../textbook/08-distribution-shift-and-robustness/00-module-map.md#53-data-poisoning-and-backdoor-attacks) |
| 36.1 | Practical · Training under one distribution and evaluating under a shifted one | [Required · P1 Shifted evaluation](../textbook/08-distribution-shift-and-robustness/00-module-map.md#p1-shifted-evaluation) |
| 36.2 | Practical · correction by importance weighting | [Required · P2 Weighting correction](../textbook/08-distribution-shift-and-robustness/00-module-map.md#p2-weighting-correction) |
| 36.3 | Practical · an L∞-bounded perturbation of a linear classifier with the resulting accuracy drop measured. | [Required · P3 Bounded accuracy loss](../textbook/08-distribution-shift-and-robustness/00-module-map.md#p3-bounded-accuracy-loss) |

## Module 09

**Kernel Methods and Support Vector Machines** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 38 | Module 9 — Kernel Methods and Support Vector Machines (4 hours) · Working knowledge | [Module overview](../textbook/09-kernel-methods-and-svm/00-module-map.md) |
| 39.1 | Topics · Margin and the maximum-margin principle | [§1.1 Margins and constraints](../textbook/09-kernel-methods-and-svm/00-module-map.md#11-margin-and-the-maximum-margin-principle) |
| 39.2 | Topics · the hard-margin primal and its dual | [§1.2 Margins and constraints](../textbook/09-kernel-methods-and-svm/00-module-map.md#12-hard-margin-primal) · [§2.1 Reading the dual solution](../textbook/09-kernel-methods-and-svm/00-module-map.md#21-hard-margin-dual) |
| 39.3 | Topics · support vectors, sparsity and complementary slackness | [§2.2 Reading the dual solution](../textbook/09-kernel-methods-and-svm/00-module-map.md#22-support-vectors-sparsity-and-complementary-slackness) |
| 39.4 | Topics · slack variables, the soft margin and the penalty parameter C | [§2.3 Reading the dual solution](../textbook/09-kernel-methods-and-svm/00-module-map.md#23-slack-variables-the-soft-margin-and-the-penalty-parameter-c) |
| 39.5 | Topics · feature maps and nonlinear boundaries | [§3.1 Replacing dot products](../textbook/09-kernel-methods-and-svm/00-module-map.md#31-feature-maps-and-nonlinear-boundaries) |
| 39.6 | Topics · the kernel trick | [§3.2 Replacing dot products](../textbook/09-kernel-methods-and-svm/00-module-map.md#32-kernel-trick) |
| 39.7 | Topics · Mercer's condition | [§3.3 Replacing dot products](../textbook/09-kernel-methods-and-svm/00-module-map.md#33-mercers-condition) |
| 39.8 | Topics · polynomial and radial basis function kernels | [§3.4 Replacing dot products](../textbook/09-kernel-methods-and-svm/00-module-map.md#34-polynomial-and-radial-basis-function-kernels) |
| 39.9 | Topics · kernel ridge regression. | [§4.1 Kernel ridge as a comparison](../textbook/09-kernel-methods-and-svm/00-module-map.md#41-kernel-ridge-regression) |
| 40.1 | Practical · Support vector classification through scikit-learn, inspecting dual coefficients, support vectors and the effect of C and kernel width. No implementation from scratch. | [Required · P1 Library inspection](../textbook/09-kernel-methods-and-svm/00-module-map.md#p1-library-inspection) |

## Module 10

**Trees and Ensembles** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 41 | Module 10 — Trees and Ensembles (5 hours) · Working knowledge | [Module overview](../textbook/10-trees-and-ensembles/00-module-map.md) |
| 42.1 | Trees · Tree representation and axis-parallel partitioning | [§1.1 Choosing a split](../textbook/10-trees-and-ensembles/00-module-map.md#11-tree-representation-and-axis-parallel-partitioning) |
| 42.2 | Trees · entropy, information gain, gain ratio and the Gini index | [§1.2 Choosing a split](../textbook/10-trees-and-ensembles/00-module-map.md#12-entropy-information-gain-gain-ratio-and-the-gini-index) |
| 42.3 | Trees · ID3 and CART | [§1.3 Choosing a split](../textbook/10-trees-and-ensembles/00-module-map.md#13-id3-and-cart) |
| 42.4 | Trees · pruning | [§2.2 Growing a usable tree](../textbook/10-trees-and-ensembles/00-module-map.md#22-pruning) |
| 42.5 | Trees · continuous attributes and missing values | [§2.1 Growing a usable tree](../textbook/10-trees-and-ensembles/00-module-map.md#21-continuous-attributes-and-missing-values) |
| 42.6 | Trees · regression trees | [§1.4 Choosing a split](../textbook/10-trees-and-ensembles/00-module-map.md#14-regression-trees) |
| 42.7 | Trees · interpretability and instability. | [§2.3 Growing a usable tree](../textbook/10-trees-and-ensembles/00-module-map.md#23-interpretability-and-instability) |
| 43.1 | Ensembles · Bagging and the bootstrap | [§3.1 Averages of unstable trees](../textbook/10-trees-and-ensembles/00-module-map.md#31-bagging-and-the-bootstrap) |
| 43.2 | Ensembles · out-of-bag error | [§3.2 Averages of unstable trees](../textbook/10-trees-and-ensembles/00-module-map.md#32-out-of-bag-error) |
| 43.3 | Ensembles · variance reduction by averaging and the pairwise-correlation limit | [§3.3 Averages of unstable trees](../textbook/10-trees-and-ensembles/00-module-map.md#33-variance-reduction-by-averaging-and-the-pairwise-correlation-limit) |
| 43.4 | Ensembles · random forests and random feature subsets | [§3.4 Averages of unstable trees](../textbook/10-trees-and-ensembles/00-module-map.md#34-random-forests-and-random-feature-subsets) |
| 43.5 | Ensembles · variable importance by impurity and by permutation | [§3.5 Averages of unstable trees](../textbook/10-trees-and-ensembles/00-module-map.md#35-variable-importance-by-impurity-and-by-permutation) |
| 43.6 | Ensembles · AdaBoost as stagewise additive modelling | [§4.1 Sequential improvement](../textbook/10-trees-and-ensembles/00-module-map.md#41-adaboost-as-stagewise-additive-modelling) |
| 43.7 | Ensembles · gradient boosting as functional gradient descent | [§4.2 Sequential improvement](../textbook/10-trees-and-ensembles/00-module-map.md#42-gradient-boosting-as-functional-gradient-descent) |
| 43.8 | Ensembles · the XGBoost objective, split gain and shrinkage | [§4.3 Sequential improvement](../textbook/10-trees-and-ensembles/00-module-map.md#43-xgboost-objective-split-gain-and-shrinkage) |
| 43.9 | Ensembles · practical tuning | [§5.1 Tuning and combining predictors](../textbook/10-trees-and-ensembles/00-module-map.md#51-practical-tuning) |
| 43.10 | Ensembles · stacking. | [§5.2 Tuning and combining predictors](../textbook/10-trees-and-ensembles/00-module-map.md#52-stacking) |
| 44.1 | Practical · CART implemented from scratch | [Required · P1 CART from scratch](../textbook/10-trees-and-ensembles/00-module-map.md#p1-cart-from-scratch) |
| 44.2 | Practical · gradient boosting for squared loss implemented from scratch | [Required · P2 Squared-loss boosting from scratch](../textbook/10-trees-and-ensembles/00-module-map.md#p2-squared-loss-boosting-from-scratch) |
| 44.3 | Practical · both benchmarked against scikit-learn and XGBoost on one tabular dataset | [Required · P3 One common benchmark](../textbook/10-trees-and-ensembles/00-module-map.md#p3-one-common-benchmark) |
| 44.4 | Practical · impurity importance compared with permutation importance. | [Required · P4 Importance comparison](../textbook/10-trees-and-ensembles/00-module-map.md#p4-importance-comparison) |

## Module 11

**Probabilistic Models and Latent Variables** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 45 | Module 11 — Probabilistic Models and Latent Variables (5 hours) · Working knowledge | [Module overview](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) |
| 46.1 | Topics · Bayes' rule in estimation | [§1.1 Updating a model](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#11-bayes-rule-in-estimation) |
| 46.2 | Topics · conjugate priors and sequential updating | [§1.2 Updating a model](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#12-conjugate-priors-and-sequential-updating) |
| 46.3 | Topics · Bayesian linear regression and the predictive distribution | [§1.3 Updating a model](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#13-bayesian-linear-regression-and-the-predictive-distribution) |
| 46.4 | Topics · the Laplace approximation | [§1.4 Updating a model](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#14-laplace-approximation) |
| 46.5 | Topics · Naïve Bayes, multinomial and Bernoulli event models, and Laplace smoothing as a Dirichlet prior | [§2.1 Counting text events](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#21-multinomial-and-bernoulli-event-models) · [§2.2 Counting text events](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#22-laplace-smoothing-as-a-dirichlet-prior) |
| 46.6 | Topics · latent variable models | [§3.1 Unobserved membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#31-latent-variable-models) |
| 46.7 | Topics · mixture distributions | [§3.2 Unobserved membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#32-mixture-distributions) |
| 46.8 | Topics · Gaussian mixture models and soft assignment | [§3.3 Unobserved membership](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#33-gaussian-mixture-models-and-soft-assignment) |
| 46.9 | Topics · expectation-maximization derived from the evidence lower bound | [§4.1 Fitting a mixture](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#41-expectation-maximization-derived-from-the-evidence-lower-bound) |
| 46.10 | Topics · monotonic convergence and local optima | [§4.2 Fitting a mixture](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#42-monotonic-convergence-and-local-optima) |
| 46.11 | Topics · variational inference and the mean-field approximation. | [§5.1 Restricted posterior families](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#51-variational-inference-and-the-mean-field-approximation) |
| 47.1 | Practical · Gaussian mixture EM implemented from scratch, with the evidence lower bound plotted per iteration | [Required · P1 Gaussian mixture EM from scratch](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#p1-gaussian-mixture-em-from-scratch) |
| 47.2 | Practical · a multinomial Naïve Bayes text classifier. | [Required · P2 Multinomial text model](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md#p2-multinomial-text-model) |

## Module 12

**Dimensionality Reduction and Representation Analysis** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 48 | Module 12 — Dimensionality Reduction and Representation Analysis (4 hours) · Working knowledge | [Module overview](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) |
| 49.1 | Topics · Principal component analysis as variance maximization and as the singular value decomposition of centred data | [§1.1 Principal directions and reconstruction](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#11-pca-as-variance-maximization) · [§1.2 Principal directions and reconstruction](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#12-pca-as-the-svd-of-centred-data) |
| 49.2 | Topics · component selection | [§1.4 Principal directions and reconstruction](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#14-component-selection) |
| 49.3 | Topics · whitening | [§2.1 What changes with the representation?](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#21-whitening) |
| 49.4 | Topics · probabilistic PCA | [§2.2 What changes with the representation?](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#22-probabilistic-pca) |
| 49.5 | Topics · kernel PCA | [§2.3 What changes with the representation?](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#23-kernel-pca) |
| 49.6 | Topics · the Johnson–Lindenstrauss lemma and random projections | [§3.2 Preserving distances](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#32-johnsonlindenstrauss-lemma-and-random-projections) |
| 49.7 | Topics · matrix factorization | [§1.3 Principal directions and reconstruction](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#13-matrix-factorization) |
| 49.8 | Topics · distance and cosine similarity in high dimensions | [§3.1 Preserving distances](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#31-distance-and-cosine-similarity-in-high-dimensions) |
| 49.9 | Topics · t-SNE and UMAP, and the limits of their embeddings | [§4.1 Interpreting embeddings](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#41-t-sne-and-umap-and-the-limits-of-their-embeddings) |
| 49.10 | Topics · geometric analysis of learned representations. | [§4.2 Interpreting embeddings](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#42-geometric-analysis-of-learned-representations) |
| 50.1 | Practical · Principal component analysis by eigendecomposition and by singular value decomposition, verified to agree | [Required · P1 Two PCA routes](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#p1-two-pca-routes) |
| 50.2 | Practical · a Johnson–Lindenstrauss distance-preservation experiment | [Required · P2 Random distance preservation](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#p2-random-distance-preservation) |
| 50.3 | Practical · t-SNE and UMAP through libraries, for comparison only. | [Required · P3 Library embedding comparison](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md#p3-library-embedding-comparison) |

## Module 13

**Clustering** · Part IV · Working knowledge

| Source | Requirement | Map location |
|---|---|---|
| 51 | Module 13 — Clustering (2 hours) · Working knowledge | [Module overview](../textbook/13-clustering/00-module-map.md) |
| 52.1 | Topics · k-means, its loss and alternating minimization | [§1.1 Centroid partitions](../textbook/13-clustering/00-module-map.md#11-k-means-its-loss-and-alternating-minimization) |
| 52.2 | Topics · initialization and k-means++ | [§1.2 Centroid partitions](../textbook/13-clustering/00-module-map.md#12-initialization-and-k-means) |
| 52.3 | Topics · hierarchical agglomerative clustering and linkage | [§2.1 Merges and density](../textbook/13-clustering/00-module-map.md#21-hierarchical-agglomerative-clustering-and-linkage) |
| 52.4 | Topics · DBSCAN | [§2.2 Merges and density](../textbook/13-clustering/00-module-map.md#22-dbscan) |
| 52.5 | Topics · spectral clustering and the graph Laplacian in outline | [§3.1 Clusters in a graph](../textbook/13-clustering/00-module-map.md#31-the-graph-laplacian) · [§3.2 Clusters in a graph](../textbook/13-clustering/00-module-map.md#32-spectral-clustering-in-outline) |
| 52.6 | Topics · the silhouette and stability-based selection of k. | [§4.1 Choosing and checking a partition](../textbook/13-clustering/00-module-map.md#41-silhouette-and-stability-based-selection-of-k) |
| 53.1 | Practical · k-means implemented from scratch | [Required · P1 K-means from scratch](../textbook/13-clustering/00-module-map.md#p1-k-means-from-scratch) |
| 53.2 | Practical · the leading eigenvectors of a graph Laplacian computed on a small similarity graph | [Required · P2 Small similarity graph](../textbook/13-clustering/00-module-map.md#p2-small-similarity-graph) |
| 53.3 | Practical · DBSCAN, linkage and spectral clustering through scikit-learn. | [Required · P3 Library partitions](../textbook/13-clustering/00-module-map.md#p3-library-partitions) |

## Module 14

**Statistical Learning Theory** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 55 | Module 14 — Statistical Learning Theory (3 hours) · Recognize | [Module overview](../textbook/14-statistical-learning-theory/00-module-map.md) |
| 56.1 | Topics · Empirical and true risk | [§1.1 Reading a guarantee](../textbook/14-statistical-learning-theory/00-module-map.md#11-empirical-and-true-risk) |
| 56.2 | Topics · PAC and agnostic PAC learnability | [§1.2 Reading a guarantee](../textbook/14-statistical-learning-theory/00-module-map.md#12-pac-and-agnostic-pac-learnability) |
| 56.3 | Topics · sample complexity | [§1.3 Reading a guarantee](../textbook/14-statistical-learning-theory/00-module-map.md#13-sample-complexity) |
| 56.4 | Topics · uniform convergence | [§2.1 Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#21-uniform-convergence) |
| 56.5 | Topics · shattering and VC dimension | [§2.2 Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#22-shattering-and-vc-dimension) |
| 56.6 | Topics · the bias–complexity trade-off | [§2.3 Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#23-biascomplexity-trade-off) |
| 56.7 | Topics · Rademacher complexity | [§2.4 Controlling a class](../textbook/14-statistical-learning-theory/00-module-map.md#24-rademacher-complexity) |
| 56.8 | Topics · margin-based bounds | [§3.1 What the procedure contributes](../textbook/14-statistical-learning-theory/00-module-map.md#31-margin-based-bounds) |
| 56.9 | Topics · algorithmic stability | [§3.2 What the procedure contributes](../textbook/14-statistical-learning-theory/00-module-map.md#32-algorithmic-stability) |
| 56.10 | Topics · the no-free-lunch theorem | [§4.1 When a guarantee is inconclusive](../textbook/14-statistical-learning-theory/00-module-map.md#41-no-free-lunch-theorem) |
| 56.11 | Topics · double descent, benign overfitting and the limits of uniform convergence. | [§4.2 When a guarantee is inconclusive](../textbook/14-statistical-learning-theory/00-module-map.md#42-double-descent-benign-overfitting-and-the-limits-of-uniform-convergence) |
| 57.1 | Practical · None. Optionally, an empirical estimate of Rademacher complexity by fitting random labels. | [Optional · P1 random-label estimate](../textbook/14-statistical-learning-theory/00-module-map.md#p1-optional-random-label-estimate) |

## Module 15

**Probabilistic Graphical Models** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 58 | Module 15 — Probabilistic Graphical Models (2 hours) · Recognize | [Module overview](../textbook/15-probabilistic-graphical-models/00-module-map.md) |
| 59.1 | Topics · Bayesian networks and factorization over parents | [§1.1 Reading a directed model](../textbook/15-probabilistic-graphical-models/00-module-map.md#11-bayesian-networks-and-factorization-over-parents) |
| 59.2 | Topics · conditional independence | [§1.2 Reading a directed model](../textbook/15-probabilistic-graphical-models/00-module-map.md#12-conditional-independence) |
| 59.3 | Topics · the Markov blanket | [§1.3 Reading a directed model](../textbook/15-probabilistic-graphical-models/00-module-map.md#13-markov-blanket) |
| 59.4 | Topics · Markov random fields, cliques and potential functions | [§2.1 Undirected and factor representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#21-markov-random-fields-cliques-and-potential-functions) |
| 59.5 | Topics · moralization | [§2.2 Undirected and factor representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#22-moralization) |
| 59.6 | Topics · factor graphs | [§2.3 Undirected and factor representations](../textbook/15-probabilistic-graphical-models/00-module-map.md#23-factor-graphs) |
| 59.7 | Topics · the sum-product and max-sum algorithms in outline | [§3.1 Two inference questions](../textbook/15-probabilistic-graphical-models/00-module-map.md#31-sum-product-and-max-sum-algorithms-in-outline) |
| 59.8 | Topics · hidden Markov models, the forward–backward algorithm and the Viterbi algorithm. | [§4.1 Hidden sequences](../textbook/15-probabilistic-graphical-models/00-module-map.md#41-hidden-markov-models) · [§4.2 Hidden sequences](../textbook/15-probabilistic-graphical-models/00-module-map.md#42-forwardbackward-and-viterbi-algorithms) |
| 60.1 | Practical · Optional, for course examination: the forward–backward and Viterbi algorithms for a small hidden Markov model, verified against brute-force enumeration. | [Optional · P1 examination exercise](../textbook/15-probabilistic-graphical-models/00-module-map.md#p1-optional-examination-exercise) |

## Module 16

**Learning Beyond Full Supervision** · Part V · Recognize

| Source | Requirement | Map location |
|---|---|---|
| 61 | Module 16 — Learning Beyond Full Supervision (1 hour) · Recognize | [Module overview](../textbook/16-learning-beyond-full-supervision/00-module-map.md) |
| 62.1 | Topics · Semi-supervised learning and the smoothness, cluster and manifold assumptions | [§1.1 Learning from nearby examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#11-semi-supervised-learning-and-the-smoothness-cluster-and-manifold-assumptions) |
| 62.2 | Topics · self-training and pseudo-labelling | [§1.2 Learning from nearby examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#12-self-training-and-pseudo-labelling) |
| 62.3 | Topics · graph-based label propagation | [§1.3 Learning from nearby examples](../textbook/16-learning-beyond-full-supervision/00-module-map.md#13-graph-based-label-propagation) |
| 62.4 | Topics · active learning and query strategies | [§2.1 Choosing questions for a human](../textbook/16-learning-beyond-full-supervision/00-module-map.md#21-active-learning-and-query-strategies) |
| 62.5 | Topics · transfer learning and fine-tuning | [§3.1 Reusing information across tasks](../textbook/16-learning-beyond-full-supervision/00-module-map.md#31-transfer-learning-and-fine-tuning) |
| 62.6 | Topics · multi-task learning | [§3.2 Reusing information across tasks](../textbook/16-learning-beyond-full-supervision/00-module-map.md#32-multi-task-learning) |
| 62.7 | Topics · self-supervised objectives constructed from unlabelled data. | [§4.1 Supervision constructed from data](../textbook/16-learning-beyond-full-supervision/00-module-map.md#41-self-supervised-objectives-constructed-from-unlabelled-data) |
| 63.1 | Practical · None. | [No practical](../textbook/16-learning-beyond-full-supervision/00-module-map.md#practical-work-and-verification) |

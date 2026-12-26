# Machine Learning Syllabus

Nov 30, 2026 · @Abhisek Kar

Sixteen modules in classical machine learning, approximately 60 hours, tiered by the depth required for research on LLM reasoning and security. Each module is marked Deep, Working knowledge or Recognize, and lists its practical work. Every from-scratch implementation is verified against a reference library by assertion. Python, NumPy, scikit-learn and matplotlib throughout; one repository, one directory per module.

[Coverage](syllabus-coverage.md) · [Roadmap](course-roadmap.md) · [Module index](module-index.md) · [Progress](../progress.md)

This is the complete course syllabus. The [original text](syllabus-source.md) fixes scope. The hours are planning estimates. The numbered maps organize the work and may include separately approved extensions.

## Part I: Core Toolkit (14 hours)

### Module 1 — Mathematical Foundations (6 hours) · Deep

[Module map](../textbook/01-mathematical-foundations/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-01)

**Linear algebra.** Vector spaces, basis and rank; inner products, norms and orthogonality; orthogonal projection onto a subspace; the Moore–Penrose pseudo-inverse; eigenvalues and eigenvectors; the spectral theorem; positive semi-definiteness; quadratic forms; the singular value decomposition and low-rank approximation; matrix calculus and gradients of matrix expressions.

**Probability and statistics.** Random variables; expectation, variance and covariance; the multivariate Gaussian, conditioning and marginalization; exponential families and sufficient statistics; maximum likelihood and maximum a posteriori estimation; conjugate priors; bias, variance and consistency of estimators; Markov, Chebyshev and Hoeffding inequalities; laws of large numbers; the central limit theorem; the bootstrap.

**Optimization.** Convex sets and functions; first- and second-order conditions; gradient descent and convergence rates; stochastic gradient descent, mini-batching and momentum; Newton and quasi-Newton methods; constrained optimization; the Lagrangian; weak and strong duality; Karush–Kuhn–Tucker conditions; subgradients and proximal operators; coordinate descent.

**Practical.** Least squares by normal equations, QR and the singular value decomposition, compared for numerical conditioning; gradient descent, stochastic gradient descent and momentum on a single convergence plot; verification of the Gaussian conditional formula by sampling.

### Module 2 — Generalization and Model Fitting (4 hours) · Deep

[Module map](../textbook/02-generalization-and-model-fitting/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-02)

**Topics.** Learning as function estimation; the supervised and unsupervised settings; hypothesis space and inductive bias; concept learning, version spaces and candidate elimination, as course background; empirical risk minimization; loss functions and their properties; training, validation and test discipline; overfitting and underfitting; capacity and complexity; the bias–variance decomposition; regularization; structural risk minimization; the no-free-lunch theorem; discriminative and generative formulations; double descent.

**Practical.** Bias–variance curves estimated by resampling; a learning curve over training-set size; a regularization sweep spanning underfitting to overfitting.

### Module 3 — Linear and Logistic Models (4 hours) · Deep

[Module map](../textbook/03-linear-and-logistic-models/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-03)

**Topics.** Linear basis function models; least squares as maximum likelihood under Gaussian noise; the normal equations and their projection geometry; rank deficiency and the pseudo-inverse; ridge regression, the Lasso and elastic net; sparsity; logistic regression, its likelihood, gradient and Hessian; iteratively reweighted least squares; softmax regression for K classes; linear probes fitted on learned representations; generative and discriminative estimation and their sample complexity; class imbalance, thresholding and cost-sensitive loss.

**Practical.** Ridge regression; the Lasso by coordinate descent; logistic regression by gradient descent; a linear probe fitted on pre-computed embeddings.

## Part II: Measurement and Empirical Inference (12 hours)

### Module 4 — Performance Estimation and Metrics (4 hours) · Deep

[Module map](../textbook/04-performance-estimation-and-metrics/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-04)

**Estimation.** Hold-out estimation and the variance of its estimate; k-fold and leave-one-out cross-validation; the choice of k; stratification; repeated and nested cross-validation; cross-validation for model selection and hyperparameter search; data leakage, group structure and temporal ordering; benchmark contamination; selection versus estimation; selection bias from a reused validation set.

**Metrics.** Accuracy under class imbalance; precision, recall and the F measures; ROC and precision–recall curves; AUC and its interpretation; confusion-matrix measures; proper scoring rules; log loss and the Brier score; the calibration–refinement decomposition; regression metrics and outlier sensitivity.

**Practical.** k-fold and nested cross-validation implemented directly; ROC and precision–recall curves computed from raw scores; a worked case in which leakage inflates reported accuracy.

### Module 5 — Uncertainty, Calibration and Conformal Prediction (4 hours) · Deep

[Module map](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-05)

**Uncertainty in a measured quantity.** Sampling error in an estimated proportion; Wald, Wilson and Clopper–Pearson intervals; bootstrap confidence intervals; variance across random seeds, prompts and orderings; reporting a rate with its interval.

**Calibration.** Calibration as distinct from accuracy; reliability diagrams; expected calibration error and binning artefacts; Platt scaling, isotonic regression and temperature scaling.

**Conformal prediction.** Exchangeability and distribution-free marginal coverage; the conformal quantile adjustment; split and full conformal prediction; adaptive prediction sets; conformalized quantile regression; conformal prediction under covariate shift.

**Practical.** Wald, Wilson and Clopper–Pearson intervals for an observed success rate; a bootstrap confidence interval; a reliability diagram before and after temperature scaling; split conformal prediction with empirical coverage measured against the target level.

### Module 6 — Experimental Design and Measurement Validity (4 hours) · Deep

[Module map](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-06)

**Design.** Hypothesis formulation and falsifiability; baselines and equal tuning effort; ablation design; paired comparison and paired significance tests; effect size and statistical power; multiple comparisons and false discovery rate; pre-specifying the analysis; seed and ordering effects.

**Validity and measurement.** Construct validity, namely whether the metric measures the claim; label noise; annotation protocols; inter-rater agreement, Cohen's kappa and Fleiss' kappa; validating an automated judge against human labels; reproducibility, configuration logging and environment capture.

**Practical.** An experiment harness with seed control, configuration logging and result capture; a paired significance test between two systems; Cohen's kappa computed from two annotators' labels on the same items.

## Part III: Causality and Distribution Shift (8 hours)

### Module 7 — Causal Inference and Mediation (4 hours) · Deep

[Module map](../textbook/07-causal-inference-and-mediation/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-07)

**Topics.** Association, intervention and counterfactual; structural causal models; graphs, interventions and the do-operator; confounding; the backdoor and frontdoor criteria; adjustment formulas; d-separation as a tool for choosing an adjustment set; colliders and selection bias; Simpson's paradox; randomized and controlled intervention; mediation analysis; direct, indirect and total effects; instrumental variables; propensity scores and matching; limits of causal discovery from observational data.

**Practical.** A simulated confounded dataset in which naive regression recovers the wrong effect and backdoor adjustment recovers the correct one; a collider simulation showing dependence induced by conditioning; a mediation simulation separating direct from indirect effect.

### Module 8 — Distribution Shift and Robustness (4 hours) · Deep

[Module map](../textbook/08-distribution-shift-and-robustness/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-08)

**Topics.** Covariate shift, label shift and concept drift; importance weighting and the variance of weighted estimators; density-ratio estimation; domain adaptation and the divergence-based bound; out-of-distribution detection; spurious correlation and shortcut learning; distributionally robust optimization; group distributional robustness; adversarial perturbation as constrained optimization; robust risk and the accuracy–robustness trade-off; data poisoning and backdoor attacks.

**Practical.** Training under one distribution and evaluating under a shifted one; correction by importance weighting; an L∞-bounded perturbation of a linear classifier with the resulting accuracy drop measured.

## Part IV: Methods at Working Depth (20 hours)

### Module 9 — Kernel Methods and Support Vector Machines (4 hours) · Working knowledge

[Module map](../textbook/09-kernel-methods-and-svm/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-09)

**Topics.** Margin and the maximum-margin principle; the hard-margin primal and its dual; support vectors, sparsity and complementary slackness; slack variables, the soft margin and the penalty parameter C; feature maps and nonlinear boundaries; the kernel trick; Mercer's condition; polynomial and radial basis function kernels; kernel ridge regression.

**Practical.** Support vector classification through scikit-learn, inspecting dual coefficients, support vectors and the effect of C and kernel width. No implementation from scratch.

### Module 10 — Trees and Ensembles (5 hours) · Working knowledge

[Module map](../textbook/10-trees-and-ensembles/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-10)

**Trees.** Tree representation and axis-parallel partitioning; entropy, information gain, gain ratio and the Gini index; ID3 and CART; pruning; continuous attributes and missing values; regression trees; interpretability and instability.

**Ensembles.** Bagging and the bootstrap; out-of-bag error; variance reduction by averaging and the pairwise-correlation limit; random forests and random feature subsets; variable importance by impurity and by permutation; AdaBoost as stagewise additive modelling; gradient boosting as functional gradient descent; the XGBoost objective, split gain and shrinkage; practical tuning; stacking.

**Practical.** CART implemented from scratch; gradient boosting for squared loss implemented from scratch; both benchmarked against scikit-learn and XGBoost on one tabular dataset; impurity importance compared with permutation importance.

### Module 11 — Probabilistic Models and Latent Variables (5 hours) · Working knowledge

[Module map](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-11)

**Topics.** Bayes' rule in estimation; conjugate priors and sequential updating; Bayesian linear regression and the predictive distribution; the Laplace approximation; Naïve Bayes, multinomial and Bernoulli event models, and Laplace smoothing as a Dirichlet prior; latent variable models; mixture distributions; Gaussian mixture models and soft assignment; expectation-maximization derived from the evidence lower bound; monotonic convergence and local optima; variational inference and the mean-field approximation.

**Practical.** Gaussian mixture EM implemented from scratch, with the evidence lower bound plotted per iteration; a multinomial Naïve Bayes text classifier.

### Module 12 — Dimensionality Reduction and Representation Analysis (4 hours) · Working knowledge

[Module map](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-12)

**Topics.** Principal component analysis as variance maximization and as the singular value decomposition of centred data; component selection; whitening; probabilistic PCA; kernel PCA; the Johnson–Lindenstrauss lemma and random projections; matrix factorization; distance and cosine similarity in high dimensions; t-SNE and UMAP, and the limits of their embeddings; geometric analysis of learned representations.

**Practical.** Principal component analysis by eigendecomposition and by singular value decomposition, verified to agree; a Johnson–Lindenstrauss distance-preservation experiment; t-SNE and UMAP through libraries, for comparison only.

### Module 13 — Clustering (2 hours) · Working knowledge

[Module map](../textbook/13-clustering/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-13)

**Topics.** k-means, its loss and alternating minimization; initialization and k-means++; hierarchical agglomerative clustering and linkage; DBSCAN; spectral clustering and the graph Laplacian in outline; the silhouette and stability-based selection of k.

**Practical.** k-means implemented from scratch; the leading eigenvectors of a graph Laplacian computed on a small similarity graph; DBSCAN, linkage and spectral clustering through scikit-learn.

## Part V: Reference Topics (6 hours)

### Module 14 — Statistical Learning Theory (3 hours) · Recognize

[Module map](../textbook/14-statistical-learning-theory/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-14)

**Topics.** Empirical and true risk; PAC and agnostic PAC learnability; sample complexity; uniform convergence; shattering and VC dimension; the bias–complexity trade-off; Rademacher complexity; margin-based bounds; algorithmic stability; the no-free-lunch theorem; double descent, benign overfitting and the limits of uniform convergence.

**Practical.** None. Optionally, an empirical estimate of Rademacher complexity by fitting random labels.

### Module 15 — Probabilistic Graphical Models (2 hours) · Recognize

[Module map](../textbook/15-probabilistic-graphical-models/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-15)

**Topics.** Bayesian networks and factorization over parents; conditional independence; the Markov blanket; Markov random fields, cliques and potential functions; moralization; factor graphs; the sum-product and max-sum algorithms in outline; hidden Markov models, the forward–backward algorithm and the Viterbi algorithm.

**Practical.** Optional, for course examination: the forward–backward and Viterbi algorithms for a small hidden Markov model, verified against brute-force enumeration.

### Module 16 — Learning Beyond Full Supervision (1 hour) · Recognize

[Module map](../textbook/16-learning-beyond-full-supervision/00-module-map.md) · [Requirement locations](syllabus-coverage.md#module-16)

**Topics.** Semi-supervised learning and the smoothness, cluster and manifold assumptions; self-training and pseudo-labelling; graph-based label propagation; active learning and query strategies; transfer learning and fine-tuning; multi-task learning; self-supervised objectives constructed from unlabelled data.

**Practical.** None.

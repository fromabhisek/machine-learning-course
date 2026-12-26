# Machine Learning Syllabus

Sixteen modules, organized into five parts. The syllabus is research-oriented and prioritizes methods relevant to LLM reasoning, security, robustness and empirical inference.

[Course roadmap](course-roadmap.md) · [Module index](module-index.md) · [Progress](../progress.md)

## Part I — Core Toolkit (14 hours in the original plan)

1. **Mathematical Foundations — Deep (6h):** linear algebra, probability and statistics, matrix calculus, optimization, constrained optimization and KKT conditions. Practical work: least squares by normal equations, QR and SVD; gradient methods; Gaussian conditional sampling verification. [Map 01](../textbook/01-mathematical-foundations/00-module-map.md)
2. **Generalization and Model Fitting — Deep (4h):** learning as function estimation, ERM, loss, train/validation/test discipline, overfitting, capacity, bias–variance, regularization, structural risk, no-free-lunch and double descent. Practical work: resampling curves, learning curves and regularization sweeps. [Map 02](../textbook/02-generalization-and-model-fitting/00-module-map.md)
3. **Linear and Logistic Models — Deep (4h):** linear basis models, likelihood, projection geometry, pseudo-inverse, ridge, Lasso, elastic net, logistic and softmax regression, IRLS, probes, generative/discriminative estimation, imbalance and cost-sensitive loss. Practical work: ridge, Lasso coordinate descent, logistic regression and a linear probe. [Map 03](../textbook/03-linear-and-logistic-models/00-module-map.md)

## Part II — Measurement and Empirical Inference (12 hours)

4. **Performance Estimation and Metrics — Deep (4h):** hold-out, k-fold, LOOCV, nested CV, leakage, contamination, selection bias, classification metrics, ROC/PR, AUC, proper scoring rules, calibration-related metrics and regression metrics. Practical work: direct k-fold/nested CV, curves and leakage case study. [Map 04](../textbook/04-performance-estimation-and-metrics/00-module-map.md)
5. **Uncertainty, Calibration and Conformal Prediction — Deep (4h):** confidence intervals, bootstrap, seed/prompt/order variance, reliability diagrams, ECE, Platt/isotonic/temperature scaling, conformal prediction, prediction sets and covariate shift. Practical work: intervals, bootstrap, calibration and split conformal coverage. [Map 05](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md)
6. **Experimental Design and Measurement Validity — Deep (4h):** hypotheses, baselines, ablations, paired tests, effect size, power, multiple comparisons, FDR, preregistration, annotation, kappa, judge validation and reproducibility. Practical work: experiment harness, paired test and Cohen's kappa. [Map 06](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md)

## Part III — Causality and Distribution Shift (8 hours)

7. **Causal Inference and Mediation — Deep (4h):** SCMs, DAGs, interventions, do-operator, confounding, backdoor/frontdoor, d-separation, colliders, Simpson's paradox, mediation, instruments, propensity scores and causal-discovery limits. Practical work: confounding, collider and mediation simulations. [Map 07](../textbook/07-causal-inference-and-mediation/00-module-map.md)
8. **Distribution Shift and Robustness — Deep (4h):** covariate/label shift, concept drift, importance weighting, density ratios, domain adaptation, OOD detection, shortcuts, DRO, adversarial perturbation, robust risk, poisoning and backdoors. Practical work: shifted evaluation, weighting correction and bounded perturbation. [Map 08](../textbook/08-distribution-shift-and-robustness/00-module-map.md)

## Part IV — Methods at Working Depth (20 hours)

9. **Kernel Methods and SVM — Working knowledge (4h):** margins, primal/dual, support vectors, slack, kernels, Mercer's condition, polynomial/RBF kernels and kernel ridge. Practical work: scikit-learn inspection of coefficients, support vectors, C and width. [Map 09](../textbook/09-kernel-methods-and-svm/00-module-map.md)
10. **Trees and Ensembles — Working knowledge (5h):** tree partitions, entropy, information gain, Gini, ID3, CART, pruning, missing values, regression trees, bagging, OOB error, random forests, importance, AdaBoost, gradient boosting, XGBoost and stacking. Practical work: CART and squared-loss boosting from scratch, benchmarking and importance comparison. [Map 10](../textbook/10-trees-and-ensembles/00-module-map.md)
11. **Probabilistic Models and Latent Variables — Working knowledge (5h):** Bayes, conjugacy, Bayesian regression, Laplace approximation, Naive Bayes, mixtures, GMM, EM, ELBO, local optima, variational inference and mean-field. Practical work: GMM EM and multinomial Naive Bayes. [Map 11](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md)
12. **Dimensionality Reduction and Representation Analysis — Working knowledge (4h):** PCA, SVD, whitening, probabilistic/kernel PCA, Johnson–Lindenstrauss, random projections, matrix factorization, high-dimensional distance, t-SNE, UMAP and representation geometry. Practical work: PCA by eigendecomposition/SVD and distance preservation. [Map 12](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md)
13. **Clustering — Working knowledge (2h):** k-means, initialization, hierarchical clustering, DBSCAN, spectral clustering, graph Laplacian, silhouette and stability. Practical work: k-means and leading graph-Laplacian eigenvectors from scratch; library comparisons. [Map 13](../textbook/13-clustering/00-module-map.md)

## Part V — Reference Topics (6 hours)

14. **Statistical Learning Theory — Recognize (3h):** risk, PAC, sample complexity, uniform convergence, VC dimension, Rademacher complexity, margin bounds, stability, no-free-lunch, double descent and benign overfitting. [Map 14](../textbook/14-statistical-learning-theory/00-module-map.md)
15. **Probabilistic Graphical Models — Recognize (2h):** Bayesian networks, conditional independence, Markov blankets, MRFs, factor graphs, sum-product/max-sum and HMM forward–backward/Viterbi. [Map 15](../textbook/15-probabilistic-graphical-models/00-module-map.md)
16. **Learning Beyond Full Supervision — Recognize (1h):** semi-supervised learning, pseudo-labelling, graph propagation, active learning, transfer learning, multi-task learning and self-supervised objectives. [Map 16](../textbook/16-learning-beyond-full-supervision/00-module-map.md)

The original hour estimates are planning references, not constraints on the quality or pace of the study material.

# Module 1 — Mathematical Foundations

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-01) · [Progress](../../progress.md)

**Approved sequence · Deep · Expanded coverage after review**

By the end, you should be able to defend three decisions on unfamiliar data. Which least-squares solution can you trust? What does observing one variable tell you about another? How can you tell whether an optimization algorithm has found a valid solution?

The [syllabus](../../docs/syllabus.md) assigns **Deep** to the entire module. Every subchapter, including each required practical, inherits the depth in its row. No topic here is assigned Working knowledge or Recognize. The original syllabus includes the estimator and optimizer topics clarified during review. The detailed supporting material remains part of this approved plan. Six hours is a historical planning figure. Advance by demonstrating mastery, with time for failed attempts and revision.

## How to use the map

Read in order. The dependency column gives the earlier chapters to revisit if a step is difficult. Subchapters within a row run left to right. The three strands meet in a final transfer exercise.

- **Entry.** Start with counting and ordinary arithmetic. Check signed numbers, fractions, powers and rearranging a simple equality with worked remediation before use. Introduce functions, indices and sums in 01. Teach Python values, loops, functions, arrays, shapes, assertions and notebook execution alongside the first calculations. No prior linear algebra, calculus, probability or ML course is assumed.
- **Notation.** Use column vectors, $x^\top$ for the transpose of $x$, and $X$ with $n$ rows of observations and $d$ feature columns. Use $y$ for observed targets, $w$ for coefficients and $Xw-y$ for the residual. Use $U,V$ for random quantities, $u,v$ for realizations, $\mu$ for a mean and $\Sigma$ for covariance. Use column gradients and state the input and output dimensions of every derivative.
- **Chapter contract.** Start with a concrete question and a prediction in *Build Your Mental Model*. Define each symbol before use. For each important equation, connect the prediction to a derivation, a hand calculation, the corresponding operations in code and a check. State hypotheses before proofs. Explain any omitted step and why. Separate mathematical conclusions from observations.
- **Required practice per chapter.** Complete the listed tasks plus a worked example, an independent numerical variant, a proof or derivation, a counterexample to a misconception, an implementation or computation check and an unfamiliar application. Explain the result without notes. Provide separate worked solutions, glossary, revision sheet and mastery checklist. The tasks below set the minimum evidence for each chapter.

## Linear algebra

**How much information do the columns contain?**

| Chapter | Depth | Ordered subchapters | Depends on and why here |
|---|---|---|---|
| 01 · [From numbers to vectors](01-from-numbers-to-vectors.md) | Deep | 1.1 Variables, functions, indices and sums · 1.2 Coordinates and linear combinations · 1.3 Dot products, lengths, angles and distances · 1.4 Unit vectors and similarity · 1.5 NumPy checks and numerical limits · 1.6 Interpreting model comparisons | Entry. Measuring direction and size gives meaning to matrix operations. |
| 02 · [Linear maps and systems](02-linear-maps-and-systems.md) | Deep | 2.1 Matrices as maps and row measurements · 2.2 Products, composition, transpose and identity · 2.3 Elimination, pivots and inverses · 2.4 Span, basis, independence, column space, null space and rank · 2.5 Determinants and volume scaling | 01. A map can discard directions. Identify which before asking for an inverse. |
| 03 · [Projection and least squares](03-projection-and-least-squares.md) | Deep | 3.1 Vector spaces, inner products, induced norms, orthogonality and projection onto a line · 3.2 Orthogonal projection onto a subspace and orthogonal residuals · 3.3 Squared error and normal equations · 3.4 Existence, uniqueness and conditioning | 02. The column space defines attainable predictions even when the system has no exact solution. |
| 04 · [Orthogonal bases and QR](04-orthogonal-bases-and-qr.md) | Deep | 4.1 Orthonormal coordinates · 4.2 Gram–Schmidt and its modified form · 4.3 Thin QR factorization · 4.4 Triangular back substitution and loss of orthogonality | 03. A better basis solves the same projection problem without forming the normal equations. |
| 05 · Eigenvectors, SVD and rank | Deep | 5.1 Eigenvalues, eigenvectors and symmetric matrices · 5.2 Spectral theorem and quadratic forms · 5.3 Positive semidefiniteness and square roots · 5.4 Singular value decomposition (SVD) · 5.5 Moore–Penrose pseudo-inverse, minimum norm, numerical rank and sensitivity · 5.6 Low-rank approximation by truncated SVD | 02–04. Orthogonal directions reveal what survives a transformation and how to handle redundant columns. This also prepares covariance geometry. |

### Required problems and research questions

1. Prove the dot-product bound using a squared length. Compute two similarities by hand. Rescale one vector, then try a zero vector. What would a similarity score miss about the size of a language model representation?
2. Solve systems with zero, one and infinitely many solutions. Prove rank plus nullity equals the input dimension by extending a null-space basis. Construct two different feature weights with identical predictions. Can a researcher interpret either weight uniquely?
3. Derive the normal equations by testing residuals along every column. Prove optimality by decomposing squared distance and distinguish unique fitted values from unique weights. Fit a line to three points by hand. Identify the extra assumption needed to solve for unique coefficients.
4. Factor a small tall matrix by hand, prove that orthonormal columns preserve lengths and derive the reduced triangular solve. Predict how rounding will affect two nearly identical representation features. Check the prediction in Lab A.
5. Prove the finite-dimensional real symmetric spectral theorem using a maximum on the unit sphere and induction. Supply the needed compactness and continuity argument first and use directional perturbations without assuming matrix calculus. Construct the SVD from the eigenspaces of $X^\top X$, handling zero singular values separately. Prove minimum norm by separating null-space components. Verify the four Moore–Penrose identities. Derive the best rank-k approximation in Frobenius norm and relate its squared error to discarded singular values. Explain when a small perturbation changes the apparent rank of a representation.

## Probability and statistics

**What varies across observations?**

| Chapter | Depth | Ordered subchapters | Depends on and why here |
|---|---|---|---|
| 06 · Events and evidence | Deep | 6.1 Outcomes, events, counting and probability rules · 6.2 Joint and marginal probabilities · 6.3 Conditioning, total probability and Bayes' rule · 6.4 Independence and conditional independence | 01. Start with counts so the denominator of a conditional probability is visible. |
| 07 · Random variables and distributions | Deep | 7.1 Random variables, support, probability mass and cumulative probability · 7.2 Limits, area, integrals and densities · 7.3 Bernoulli, binomial, uniform and univariate Gaussian laws (introduce the exponential function first) · 7.4 Expectation, variance and transformations | 06. Move from events to numerical outcomes before measuring their spread. |
| 08 · Joint variation | Deep | 8.1 Joint densities, marginalization and conditional densities · 8.2 Conditional expectation and total variance · 8.3 Covariance, correlation and independence · 8.4 Random vectors, covariance matrices and affine maps | 05, 07. Combine scalar variability with geometry to describe correlated measurements. |
| 09 · Samples and estimators | Deep | 9.1 Population, sample, sampling unit and independent identically distributed draws · 9.2 Sample means, variances and covariance · 9.3 Bias, variance and consistency of estimators, standard error and mean squared error · 9.4 Markov, Chebyshev and Hoeffding inequalities · 9.5 Weak and strong laws of large numbers, central limit theorem and simulation error · 9.6 Nonparametric bootstrap · 9.7 Maximum likelihood estimation, exponential families and sufficient statistics · 9.8 Maximum a posteriori (MAP) estimation and conjugate priors | 08. Quantify ordinary sampling fluctuations before deciding whether a sampler works. |
| 10 · Conditioning a Gaussian | Deep | 10.1 Multivariate normal construction and density · 10.2 Gaussian marginalization, block means and covariances · 10.3 Conditional mean and covariance · 10.4 Conditional sampling and independent verification | 05, 08–09. Matrix structure gives the prediction and sampling theory supplies the test. |

### Required problems and research questions

6. Derive Bayes' rule from joint counts. Reverse two conditionals in a toy safety-judging table, change prevalence while fixing judge error rates and recompute. Construct independent events that become dependent after conditioning.
7. Normalize a piecewise density and compute interval probabilities. Derive Bernoulli moments and binomial moments from indicators. Derive the Gaussian normalization using a two-dimensional integral, teaching the coordinate change first. Explain why a density value can exceed one and how a binary failure rate differs from a continuous score.
8. Derive total variance, prove covariance matrices are positive semidefinite and derive the covariance of a linear transformation. Build an uncorrelated dependent pair. Calculate the variance of a difference between two judges scoring the same prompts.
9. Derive the sample-mean variance and the sample-variance correction. Prove the finite-variance weak law using a probability bound. State and interpret the independent, identically distributed finite-variance central limit theorem and test its approximation on rare events. Repeat with duplicated prompts. Explain which claimed sample size is defensible.
10. Derive the conditional Gaussian by subtracting a linear prediction and proving why zero cross-covariance implies independence here. Derive the equivalent density by completing the square for nonsingular covariance. Calculate a two-variable example and verify it in Lab B. Explain why conditioning on a score cannot establish a causal effect.

### Chapter 09 · Additional required investigations in Lab B

- **9.3–9.5.** Contrast a biased consistent estimator with an unbiased inconsistent one. Prove Markov for nonnegative variables, obtain Chebyshev by squaring deviations and derive Hoeffding for independent bounded observations using an exponential moment bound. Compare bounds with simulated tail frequencies. Distinguish convergence in probability, almost surely and in distribution. Prove the strong law for bounded independent identically distributed draws via summable tail bounds. Contrast concentration with the central limit approximation.
- **9.6.** Enumerate resamples of a tiny sample with replacement, implement a seeded bootstrap standard error and check against exact enumeration. Compare row and prompt-family resampling on correlated scores. Module 5 develops interval coverage.
- **9.7–9.8.** Introduce logarithms and products before likelihood. Factor a Bernoulli sample likelihood into exponential-family form and prove sufficiency of the success count by conditioning. Derive the beta–Bernoulli posterior, compare its mean, MAP and maximum likelihood by hand, then vary prior strength at fixed counts. Use algebra for the interior mode or supply the necessary one-variable derivative first. Check against a density grid and investigate boundary modes and ties. Module 11 generalizes conjugacy to other models.

## Matrix calculus and optimization

**How do we choose and verify a solution?**

| Chapter | Depth | Ordered subchapters | Depends on and why here |
|---|---|---|---|
| 11 · From slopes to matrix calculus | Deep | 11.1 Difference quotients, limits, derivatives, exponentials and logarithms · 11.2 Product and chain rules · 11.3 Partial and directional derivatives, gradients and Jacobians · 11.4 Differentials, trace and gradients of matrix expressions · 11.5 Hessians and Taylor approximation | 03, 07. Revisit a known squared-error solution with a new tool for local change. |
| 12 · Unconstrained optimization | Deep | 12.1 Objectives, domains, local and global minima · 12.2 Convex sets and functions · 12.3 First- and second-order conditions · 12.4 Smoothness, strong convexity and conditioning · 12.5 Convex subgradients and proximal operators | 05, 11. Curvature determines what a zero gradient proves and how far to step. |
| 13 · Gradient methods | Deep | 13.1 Gradient descent and steepest directions · 13.2 Fixed steps, backtracking and convergence rates · 13.3 Stochastic gradient descent, mini-batching and momentum · 13.4 Scaling, stopping, divergence and noise · 13.5 Newton and quasi-Newton methods · 13.6 Subgradient and proximal gradient methods · 13.7 Coordinate descent | 09, 12. Combine descent geometry with sampling variability to interpret an optimization trace. |
| 14 · Constrained optimization and KKT | Deep | 14.1 Feasibility, boundaries and active constraints · 14.2 The Lagrangian, equality constraints and multipliers · 14.3 Inequalities, dual functions and weak duality · 14.4 Karush–Kuhn–Tucker (KKT) conditions, regularity, convex sufficiency and strong duality | 12–13. An unconstrained step can leave the allowed region. Replace the zero-gradient check with a certificate that accounts for the boundary. |

### Required problems and research questions

11. Derive the chain rule for composed linear maps with a differentiable outer function. Derive the gradient and Hessian of half the mean squared residual and recover 03. Derive a matrix derivative for multiple outputs. Check shapes and directional differences. How could a broadcasting error silently change a model's objective?
12. Prove the first-order convexity criterion and derive the Hessian test under twice differentiability. Classify a bowl, a saddle and a flat stationary point by hand. Construct a singular quadratic with many minima. What can a low training gradient establish about a fitted probe?
13. Derive the stable constant-step interval for a positive definite quadratic in eigenvector coordinates. Prove a smooth descent bound, contrast convergence rates for smooth convex and strongly convex objectives, and show when a sampled gradient is unbiased. Derive the momentum recurrence and check its first steps by hand. Trace three updates manually, then compare in Lab C. Separate variation due to batching from variation due to the initial weights.
14. Use inequalities written as $g_i(w) \le 0$ with nonnegative multipliers. Derive stationarity under independent active constraint gradients, primal and dual feasibility, and complementary slackness. Prove weak duality and convex KKT sufficiency. State Slater's condition for convex problems with affine equalities. Solve active and inactive cases by hand and give a failed-regularity counterexample. Interpret a bound on a toy safety score and explain why it cannot certify real-world safety.

## Practical work and verification

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Every from-scratch implementation must include an assertion against a reference library. These are planned deliverables. Keep the explanations and worked results in Markdown. Use the same module directory name under `notebooks/`, `implementations/` and `tests/`. Each lab has an executable notebook, reusable functions and pytest checks. Start with pseudocode and plain Python for the core calculation, then implement the array version in NumPy. Explain each operation, cost, memory use and numerical risks. Use library routines as independent checks or explicitly named building blocks.

### Lab A

03–05 · [01-least-squares.ipynb](../../notebooks/01-mathematical-foundations/01-least-squares.ipynb) · Chapter 03 covers normal equations. Chapter 04 adds QR. The SVD comparison follows in 05.

- **Build.** For least squares by normal equations, form the system and solve by elimination with pivoting. Implement modified Gram–Schmidt and back substitution for the thin QR decomposition (orthonormal columns Q and upper triangular R). Use NumPy's SVD factors to implement the thresholded pseudoinverse action. Derive the factorization in 05. Production SVD internals are outside the proposed implementation scope.
- **Experiment.** Fix the response and vary column separation from well separated to identical. Perturb the response separately. Compare the numerical conditioning of normal equations, QR and SVD on the same least-squares systems. Compare residual size, coefficient changes, orthogonality, runtime and numerical rank. Explain the squared condition number of the normal matrix for full column rank.
- **Tests.** Use an exact hand solution, noisy tall data, duplicated columns, a wide system and invalid dimensions. Compare with `numpy.linalg.lstsq` using a matched rank cutoff. Check reconstruction, residual orthogonality for an untruncated solve and minimum norm where appropriate. Require a clear diagnostic outside a solver's supported rank or shape. Distinguish intentional truncation from solver failure.

### Lab B

Gaussian conditional sampling verification · 06–10 · `02-conditional-gaussian.ipynb`

- **Build.** Start with simulated event counts and sample moments. Implement the block conditional mean and covariance with linear solves. Transform standard normal draws using a covariance factor. Use library random draws and factorizations. Never select samples by exact equality to a continuous observation.
- **Experiment.** Hold the joint law fixed, vary the observed value and predict which conditional moments change. Vary correlation separately. Compare draws against a hand-derived scalar conditional law and an independent construction using residuals from joint draws. Repeat at increasing sample sizes and across seeds.
- **Tests.** Check zero correlation, a known correlated pair, multivariate block shapes, symmetry and nonnegative covariance eigenvalues within roundoff. Detect invalid covariance and flag singular observed blocks for separate treatment. Compare empirical means and covariances with theory using predeclared sampling-error bounds across entries. Keep deterministic formula checks separate from stochastic checks.

### Lab C

11–13 · `03-gradient-methods.ipynb`

- **Build.** Implement the loss, gradient, central differences, full-batch descent, backtracking and seeded stochastic and mini-batch updates, and momentum. Record the stopping reason and number of examples processed.
- **Experiment.** Reuse Lab A. Hold initialization and data fixed while varying step size across the stability boundary. Then vary conditioning and batch size independently. Put gradient descent, stochastic gradient descent and momentum on a single convergence plot. Compare the same objective at equal numbers of examples processed. Report batch sizes, step sizes and momentum coefficient. Repeat with different seeds and report dispersion.
- **Tests.** Check that zero momentum recovers the corresponding ordinary update. Check the first update by hand, sweep finite-difference spacing, check a stationary start and recover the full-rank least-squares optimum against Lab A and SciPy. Verify descent under the proved full-gradient conditions. Test a deliberately unstable step along the largest-curvature direction and handle nonfinite values. Stochastic loss may rise on individual steps.

**Extensions for 12.5 and 13.5–13.7.** Derive the absolute-value subdifferential and its soft-threshold proximal operator. Verify the optimality condition below, at and above the threshold. Compare hand steps and from-scratch implementations of subgradient, proximal gradient and cyclic coordinate descent on a separable penalized quadratic with a known minimizer. Test a coupled quadratic too. Explain the role of coordinate scaling. Module 3 applies coordinate descent to Lasso.

Derive Newton’s linear system from a local quadratic and the BFGS quasi-Newton update from the secant and symmetry requirements with a specified update rule. Implement both, compare with SciPy and count derivative evaluations. Check a one-step quadratic solve, singular curvature, a failed curvature condition and step safeguards. Contrast their memory costs with gradient descent.

### Lab D

14 · `04-constraints.ipynb`

- **Build.** Enumerate active sets for a small strictly convex quadratic with linear constraints. Solve candidate systems and implement all four KKT residual checks. Document the combinatorial cost and how singular candidates are handled.
- **Experiment.** Tighten a toy score budget through the unconstrained optimum. Track the solution, objective, active set and multiplier. Compare the predicted local change in optimal value to a small budget change away from a transition.
- **Tests.** Compare a hand solution and SciPy's constrained minimizer. Include binding, slack, infeasible and redundant constraints. Inject an incorrect multiplier sign and a feasible but suboptimal point. A failed numerical solve alone cannot establish infeasibility.

For every lab, record the data source or generator, dimensions, seed, configuration, Python and package versions, tolerances and result summary. Justify tolerances from scale, precision, conditioning or sampling variability. Restart and run all cells in order, run pytest and explain discrepancies before accepting results.

### Chapter 01 · [Vector practice](../../notebooks/01-mathematical-foundations/01-vector-practice.ipynb)

Before Lab A, vary scale and direction independently, check loop calculations against NumPy and diagnose zero inputs and rounding. No matrix operations are needed.

## Visual plan

Use static Markdown figures for structure. Put changing demonstrations in the corresponding lab, with a static explanation that stands alone. Label axes and units and ask for a prediction before revealing the result.

| Where | Medium and question | What changes, what stays fixed and what to read |
|---|---|---|
| 01 | Static right triangle. How do two coordinates give one length? | Keep the endpoint fixed and compare the two perpendicular legs with the direct displacement. |
| 02 | Static area comparison. How can a square lose a dimension? | Keep the square and scale fixed. Compare the identity, an invertible map and a map with identical columns. |
| 03 | Static projection diagram. Why is the nearest residual perpendicular? | Compare candidate fitted points in one fixed subspace for one target. Mark the right angle and the two terms in the squared-distance decomposition. |
| 05 · A | Short staged animation. Which directions does a map compress? | Apply the right orthogonal factor transposed, singular scaling and left orthogonal factor in turn to a marked unit circle. Keep the matrix and axis scales fixed. Show a collapsed direction. |
| 06 | Static count table. Why do reverse conditionals differ? | Shade two denominators in the same population with the same joint count. |
| 10 · B | Interactive conditional slice. Does uncertainty depend on the observation? | Move the observed coordinate across fixed Gaussian contours and redraw the normalized conditional density. Mark its shifting mean and constant variance. |
| 13 · C | One convergence plot for the three methods. Which uses a fixed data budget best? | Fix the objective, data and start. Plot objective value against examples processed for full gradient descent, stochastic gradient descent and momentum. |
| 13 · C | Step-through animation with step-size control. Why does descent oscillate? | Advance one update at a time on fixed contours from a fixed start. Compare the path with the predicted stability interval. |
| 14 · D | Interactive boundary. When does a constraint matter? | Move one constraint while keeping the objective fixed. Mark the optimum and display the multiplier and slack. |

## Exit assessment and handoff

Use a fresh synthetic dataset with repeated prompt families, nearly redundant representation features and two noisy continuous judge scores. Document how it was generated. A probe here means a simple fitted readout of the features. The scores are measurements with assumptions, and agreement alone cannot establish correctness.

1. Identify the independent sampling unit. Compare the uncertainty claimed by treating repeated measurements as independent with the variability across independent simulated datasets.
2. Fit a readout with two direct methods and gradient descent. Defend the rank cutoff and stopping rule. Explain any disagreement between predictions and coefficient stability.
3. Predict one score conditional on the other under a justified Gaussian model. Check it on new simulated draws, then introduce a non-Gaussian mixture and identify which predictions fail.
4. Add a linear score constraint, supply a KKT certificate where applicable and state exactly what the constraint guarantees.
5. Submit a reproducible notebook, tests and a short research note with the question, assumptions, baseline, controlled change, evidence, alternative explanation and limits. Defend one unexpected result and propose a follow-up that could falsify the explanation.

Advance once the learner can derive, compute, implement, diagnose and explain each strand independently and transfer it to this new setting. Revisit 03–05 for unstable solves, 06–10 for unsupported uncertainty claims and 11–14 for invalid convergence claims.

Module 2 asks whether a fitted objective transfers to new data. Module 3 develops statistical models and probes. Modules 4–6 formalize evaluation, calibration and experimental design. Later applications include causal interpretation and robustness (7–8), constrained margins (9), probabilistic models (11) and representation geometry (12). Those applications retain their own syllabus depths.

Next · [Generalization and Model Fitting](../02-generalization-and-model-fitting/00-module-map.md)

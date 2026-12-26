# Module 9 — Kernel Methods and Support Vector Machines

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-09) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 4 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Inspect how margins, penalties and kernel choices shape a support vector machine (SVM), and distinguish the classification and regression objectives.
- Read a fitted support vector classifier through its margin and dual coefficients.
- Explain the separate effects of the penalty and kernel scale on a fixed dataset.

## Prerequisites and dependencies

01 — Use inner products, constrained optimization and duality. 03 — Compare linear decision rules and ridge regression. 08 — Interpret sensitivity near a boundary.

Use the Module 01 Lagrangian and complementary slackness directly. The geometric margin is the new object. Generalization bounds remain in Module 14.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 08](../08-distribution-shift-and-robustness/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Working knowledge**. Require the selected calculations and justifications below, practical interpretation and the specified implementations. Use the examples as models for separate exercises with worked answers.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Margins and constraints | Entry skills | — |
| 02 · Reading the dual solution | 01 | — |
| 03 · Replacing dot products | 02 | P1 |
| 04 · Kernel ridge as a comparison | 03 | — |

### 01 · Margins and constraints

Start with a linear score whose scale can change without moving the boundary.

#### 1.1 Margin and the maximum-margin principle

Distinguish geometric margin from the signed score and the full width between margin planes.

#### 1.2 Hard-margin primal

Write the hard-margin primal with an intercept and check feasibility.

**Selected mathematics.** Derive point-to-plane distance and convert the maximum-margin problem to a norm objective using a fixed functional margin. Review feasibility on linearly separable data.

**Planned worked example.** Compare two scaled equations for the same boundary. Compute distances for three labelled points.

**Independent exercise.** Mark the feasible side of each inequality and identify a sample with no hard-margin solution.

### 02 · Reading the dual solution

Use Module 01 optimality conditions to interpret coefficients in an actual fit.

#### 2.1 Hard-margin dual

Identify dot products and the equality constraint in the dual.

#### 2.2 Support vectors, sparsity and complementary slackness

Link support vectors, sparsity and complementary slackness.

#### 2.3 Slack variables, the soft margin and the penalty parameter C

Compare slack penalties as C varies while feature units stay fixed.

**Selected mathematics.** Eliminate the primal weights and intercept from the Lagrangian. Use complementary slackness to show that a strictly inactive constraint has zero multiplier. Interpret the soft-margin upper bound on dual coefficients.

**Planned worked example.** Classify a point outside the margin, a point inside it and a misclassified point by their slack values.

**Independent exercise.** Explain why the converse about zero multipliers need not hold. Reconstruct a binary decision from signed dual coefficients.

### 03 · Replacing dot products

Read the dual expression before substituting a kernel.

#### 3.1 Feature maps and nonlinear boundaries

Relate a linear separator in feature space to a nonlinear boundary in the input.

#### 3.2 Kernel trick

Identify where implicit inner products eliminate explicit feature construction.

#### 3.3 Mercer's condition

Interpret the positivity requirement and its limits as a finite diagnostic.

#### 3.4 Polynomial and radial basis function kernels

Contrast polynomial degree, offset and the RBF distance scale.

**Selected mathematics.** Expand a degree-two polynomial kernel into a finite feature map. Check positive semidefiniteness on a small Gram matrix and state the domain assumptions behind Mercer's condition. A complete spectral proof is outside the assigned depth.

**Planned worked example.** Evaluate a polynomial and a radial basis function (RBF) kernel on the same pair. Trace one kernel decision.

**Independent exercise.** Distinguish a failed finite Gram check from a proof of validity. Explain the opposite directions of RBF width and gamma.

### 04 · Kernel ridge as a comparison

Reuse the same similarities to isolate the effect of changing the objective.

#### 4.1 Kernel ridge regression

Compare regularized prediction with a support vector classifier. Keep this comparison analytical.

**Selected mathematics.** Obtain the regularized kernel system from ridge using the primal–dual linear-system identity. Contrast squared residuals with margin violations.

**Planned worked example.** Read two coefficient vectors on the same two-point kernel matrix and compute their fitted scores.

**Independent exercise.** Explain why sparse support is not generally expected in kernel ridge. Select the objective for continuous targets versus class decisions.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. Use the scikit-learn classifier throughout. No from-scratch implementation is assigned.

### P1 Library inspection

**After chapter 03.** Fit scikit-learn SVC on a fixed binary dataset with linear, polynomial and RBF kernels. Inspect the signed dual coefficients and support indices. Sweep C, then width at fixed C. No custom solver. Record the inverse relation between squared RBF width and the library gamma parameter.

**Verification.** Check the reported decision function against a hand-evaluated support-vector sum using the same intercept, class order and kernel parameters. For a linear kernel compare the explicit weight score too.

## Visualization plan

**Static.** Plot the same two-dimensional points with decision boundaries, margins and support vectors. Change one setting per panel.

Interactive C and width controls after chapter 3. Change one control at a time and retain the same points, normalization and axes. Show support-vector membership alongside the boundary.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Would a nonlinear probe separate representations that a linear probe cannot? Hold the evaluation split fixed when comparing them.

## Mastery assessment

Calculate a margin and a slack value. Trace one prediction in dual form. Submit annotated comparisons of C and width and explain when kernel ridge answers a different question.

**Transfer check.** Given an unfamiliar binary fit, identify support vectors, reconstruct a score, explain the sign convention and choose which parameter to vary next. Distinguish this objective from kernel ridge.

## Handoff

Use the kernel boundary as a comparison for tree partitions. The next module introduces a different way to represent nonlinear decisions.

Previous · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md) · Next · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md)

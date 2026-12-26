# Module 9 — Kernel Methods and Support Vector Machines

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-09) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 4 hours in the original plan · Provisional

## Objective

Inspect how margins, penalties and kernel choices shape a support vector machine (SVM), and distinguish the classification and regression objectives.

## Prerequisites and earlier modules

01 — Use inner products, constrained optimization and duality. 03 — Compare linear decision rules and ridge regression. 08 — Interpret sensitivity near a boundary.

## Provisional chapter sequence

### 01 Separating observations

Start with the maximum-margin principle. Contrast hard constraints with penalized slack.

**Scope** — Margin and the maximum-margin principle; slack variables, the soft margin and the penalty parameter C.

### 02 Primal and dual views

Derive the hard-margin dual and connect complementary slackness to which coefficients can be nonzero.

**Scope** — the hard-margin primal and its dual; support vectors, sparsity and complementary slackness.

### 03 Kernels

Use a feature map to explain nonlinear boundaries and how kernel evaluations replace explicit inner products.

**Scope** — feature maps and nonlinear boundaries; the kernel trick; Mercer's condition; polynomial and radial basis function kernels.

### 04 Kernel ridge

Contrast squared-loss fitting in a kernel space with a margin objective.

**Scope** — kernel ridge regression.

## Practice and verification

- **P1** — Support vector classification through scikit-learn, inspecting dual coefficients, support vectors and the effect of C and kernel width. No implementation from scratch.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. This module uses the library implementation throughout.

- **Implementation and experiment** — Use scikit-learn support vector classification only. Inspect dual coefficients and support vectors, then vary C and kernel width separately. Do not implement the solver from scratch.
- **Checks** — Check a hand-computed kernel matrix, reproduce binary decision scores from support vectors and compare the linear kernel with its explicit dot product.
- **Visual plan** — Plot the same two-dimensional points with decision boundaries, margins and support vectors. Change one setting per panel.

## Exercises and deliverables

Calculate a margin and a slack value. Trace one prediction in dual form. Submit annotated comparisons of C and width and explain when kernel ridge answers a different question.

## Research connection

Would a nonlinear probe separate representations that a linear probe cannot? Hold the evaluation split fixed when comparing them.

## Handoff

Use the kernel boundary as a comparison for tree partitions. The next module introduces a different way to represent nonlinear decisions.

Previous · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md) · Next · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md)

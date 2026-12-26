# Module 9 — Kernel Methods and SVM

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part IV · Working knowledge** · Planning map

## Objective

Inspect how margins, penalties and kernel choices shape a support vector machine (SVM), and distinguish the classification and regression objectives.

## Prerequisites and earlier modules

01 — Use inner products, constrained optimization and duality. 03 — Compare linear decision rules and ridge regression. 08 — Interpret sensitivity near a boundary.

## Syllabus coverage

**Topics** — margins, primal/dual, support vectors, slack, kernels, Mercer's condition, polynomial/RBF kernels and kernel ridge.

**Required practical work** — scikit-learn inspection of coefficients, support vectors, C and width.

## Provisional chapter sequence

1. **Separating observations** — Relate the margin to the weight norm, then introduce slack and the penalty C.
2. **Primal and dual views** — Identify support vectors and interpret their coefficients.
3. **Kernels** — Examine Mercer's condition and compare polynomial and radial basis function (RBF) kernels.
4. **Kernel ridge** — Contrast squared-loss fitting in a kernel space with a margin objective.

## Practice and verification

- **Implementation and experiment** — Use scikit-learn in a notebook to inspect coefficients and support vectors. Sweep C at fixed input scale, then vary RBF width at fixed C. Record how the software parameter relates inversely to squared width.
- **Checks** — Check a hand-computed kernel matrix, reproduce binary decision scores from support vectors and compare the linear kernel with its explicit dot product.
- **Visual plan** — Plot the same two-dimensional points with decision boundaries, margins and support vectors. Change one setting per panel.

## Exercises and deliverables

Calculate a margin and a slack value. Trace one prediction in dual form. Submit annotated comparisons of C and width and explain when kernel ridge answers a different question.

## Research connection

Would a nonlinear probe separate representations that a linear probe cannot? Hold the evaluation split fixed when comparing them.

## Handoff

Use the kernel boundary as a comparison for tree partitions. The next module introduces a different way to represent nonlinear decisions.

Previous · [Distribution Shift and Robustness](../08-distribution-shift-and-robustness/00-module-map.md) · Next · [Trees and Ensembles](../10-trees-and-ensembles/00-module-map.md)

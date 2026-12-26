# Module 16 — Learning Beyond Full Supervision

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Progress](../../progress.md)

**Part V · Recognize** · Planning map

## Objective

Identify where a learning signal comes from when labels are sparse, indirect or shared across tasks.

## Prerequisites and earlier modules

02 and 04 — Protect held-out evaluation. 06 — Recognize annotation and measurement limitations. 12–13 — Recall representations and similarity graphs. 15 — Distinguish probabilistic inference from label propagation.

## Syllabus coverage

**Topics** — semi-supervised learning, pseudo-labelling, graph propagation, active learning, transfer learning, multi-task learning and self-supervised objectives.

## Provisional chapter sequence

1. **Using unlabelled examples** — Recognize semi-supervised learning, pseudo-labelling and graph propagation.
2. **Choosing labels** — Contrast active learning with generating labels from a model.
3. **Sharing supervision** — Compare transfer learning with multi-task learning and identify what is reused.
4. **Creating a signal from data** — Recognize self-supervised objectives and distinguish their targets from downstream evaluation labels.

## Practice and verification

- **Implementation and experiment** — No implementation or new notebook is required. Compare study designs on paper for the same annotation budget, varying the source of supervision and holding evaluation data fixed.
- **Checks** — Trace which examples supply training signals and identify leakage, unreliable pseudo-labels and assumptions behind propagation. Check whether proposals compare like annotation budgets.
- **Visual plan** — Use a small source-of-labels table only if the designs are difficult to distinguish in prose. No animation is needed.

## Exercises and deliverables

Classify learning scenarios, diagnose a self-reinforcing error and justify one design over an alternative. Deliver a short comparison with a baseline, held-out evaluation and limits.

## Research connection

When can model-produced labels amplify a judge's mistakes in a safety dataset? Identify where independent human review would be informative.

## Handoff

This is the final module. Revisit the relevant earlier maps to justify a method, measurement and claim for an independent research question. No additional module or required capstone is implied.

Previous · [Probabilistic Graphical Models](../15-probabilistic-graphical-models/00-module-map.md) · [Return to the roadmap](../../docs/course-roadmap.md)

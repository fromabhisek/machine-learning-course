# Module 16 — Learning Beyond Full Supervision

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-16) · [Progress](../../progress.md)

**Part V · Recognize** · 1 hour in the original plan · Provisional

## Objective

Identify where a learning signal comes from when labels are sparse, indirect or shared across tasks.

## Prerequisites and earlier modules

02 and 04 — Protect held-out evaluation. 06 — Recognize annotation and measurement limitations. 12–13 — Recall representations and similarity graphs. 15 — Distinguish probabilistic inference from label propagation.

## Provisional chapter sequence

### 01 Using unlabelled examples

Match the assumptions about nearby examples, groups or lower-dimensional structure to self-training and label propagation.

**Scope** — Semi-supervised learning and the smoothness, cluster and manifold assumptions; self-training and pseudo-labelling; graph-based label propagation.

### 02 Choosing labels

Compare ways to choose which examples receive human labels.

**Scope** — active learning and query strategies.

### 03 Sharing supervision

Distinguish adapting an existing model by fine-tuning from learning several tasks jointly.

**Scope** — transfer learning and fine-tuning; multi-task learning.

### 04 Creating a signal from data

Recognize self-supervised objectives and distinguish their targets from downstream evaluation labels.

**Scope** — self-supervised objectives constructed from unlabelled data.

## Practice and verification

**Practical status** — None.

[Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply if code is written.

- **Study option** — No practical work or notebook is assigned. Use the prompts below for conceptual review only.
- **Checks** — Trace which examples supply training signals and identify leakage, unreliable pseudo-labels and assumptions behind propagation. Check whether proposals compare like annotation budgets.
- **Visual plan** — Use a small table comparing sources of labels only if the designs are difficult to distinguish in prose. No animation is needed.

## Conceptual review

Classify learning scenarios, diagnose a self-reinforcing error and justify one design over an alternative. Explain the baseline, held-out evaluation and limits in words.

## Research connection

When can model-produced labels amplify a judge's mistakes in a safety dataset? Identify where independent human review would be informative.

## Handoff

This is the final module. Revisit the relevant earlier maps to justify a method, measurement and claim for an independent research question. No additional module or required capstone is implied.

Previous · [Probabilistic Graphical Models](../15-probabilistic-graphical-models/00-module-map.md) · [Return to the roadmap](../../docs/course-roadmap.md)

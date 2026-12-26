# Module 16 — Learning Beyond Full Supervision

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-16) · [Progress](../../progress.md)

**Part V · Recognize** · 1 hour in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Recognize when an assumption about nearby examples conflicts with the label definition.
- Identify how a training target was obtained and which assumptions justify its use.
- Distinguish obtaining new labels, sharing parameters and generating targets from existing data.

## Prerequisites and dependencies

02 and 04 — Protect held-out evaluation. 06 — Recognize annotation and measurement limitations. 12–13 — Recall representations and similarity graphs. 15 — Distinguish probabilistic inference from label propagation.

Reuse the frozen probe from Module 03 as a contrast to fine-tuning and the validation design from Module 06 for judging new supervision sources.

Review as needed · [Module 02](../02-generalization-and-model-fitting/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 04](../04-performance-estimation-and-metrics/00-module-map.md) · [Module 06](../06-experimental-design-and-measurement-validity/00-module-map.md) · [Module 12](../12-dimensionality-reduction-and-representation-analysis/00-module-map.md) · [Module 13](../13-clustering/00-module-map.md) · [Module 15](../15-probabilistic-graphical-models/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Recognize**. Read the notation, identify assumptions and explain which idea applies. Use the cases as short oral or written checks with model answers. Formal proofs and derivations are outside the required assessment.

| Chapter | Builds on |
|---|---|
| 01 · Learning from nearby examples | Entry skills |
| 02 · Choosing questions for a human | 01 |
| 03 · Reusing information across tasks | 01 |
| 04 · Supervision constructed from data | 01, 03 |

### 01 · Learning from nearby examples

Locate the observed labels and name the assumption that permits using unlabelled inputs.

#### 1.1 Semi-supervised learning and the smoothness, cluster and manifold assumptions

Distinguish smoothness, cluster and manifold assumptions in semi-supervised learning.

#### 1.2 Self-training and pseudo-labelling

Identify the feedback loop in self-training and pseudo-labelling.

#### 1.3 Graph-based label propagation

Compare graph-based label propagation with probabilistic messages from Module 15.

**Mathematical reading.** Interpret a graph edge as evidence of similarity and a model score as a proposed label. No derivation of propagation updates is required.

**Planned worked example.** Compare a well-separated pair of groups with a graph containing a misleading bridge.

**Independent exercise.** Identify which assumption fails when nearby examples differ in label. Predict how an early pseudo-label error could spread.

### 02 · Choosing questions for a human

Separate acquiring a new label from reusing a prediction.

#### 2.1 Active learning and query strategies

Recognize active learning, the annotation budget and competing query strategies.

**Mathematical reading.** Interpret a ranking of candidate queries and distinguish uncertainty from representativeness. No optimization of a query policy is required.

**Planned worked example.** Given three uncertain duplicates and one novel case, compare the examples two query strategies would request.

**Independent exercise.** Explain why labels collected through active selection might misrepresent performance on a population.

### 03 · Reusing information across tasks

Specify which parameters or observations are shared.

#### 3.1 Transfer learning and fine-tuning

Distinguish transfer learning, frozen features and fine-tuning.

#### 3.2 Multi-task learning

Identify shared and task-specific components of multi-task learning.

**Mathematical reading.** Read a diagram of frozen and updated parameters and identify the task-specific terms in a weighted objective.

**Planned worked example.** Contrast adapting a pretrained encoder to one new task with training shared features for two outcomes.

**Independent exercise.** Identify a plausible case of harmful transfer and the comparison that would reveal it.

### 04 · Supervision constructed from data

Trace the target back to its origin before interpreting pretraining success.

#### 4.1 Self-supervised objectives constructed from unlabelled data

Identify self-supervised targets constructed from unlabelled data and the assumptions behind reuse.

**Mathematical reading.** Recognize a target formed from the input itself and distinguish its prediction loss from a downstream evaluation metric.

**Planned worked example.** Contrast a withheld token, a model-generated class and a human judgment for the same text.

**Independent exercise.** Classify the three sources of supervision and challenge a claim that predicting tokens alone verifies reasoning safety.

## Practical work and verification

**Syllabus status.** None.

No implementation, notebook, experiment or automated numerical test is assigned. Check the learner’s reasoning using the cases above.

## Visualization plan

Use a static table only when the same examples can receive targets from different sources. Compare who supplies each target and where errors enter. No parameter sweep or animation is necessary.

## Research connection

When can model-produced labels amplify a judge's mistakes in a safety dataset? Identify where independent human review would be informative.

## Mastery assessment

Classify learning scenarios, diagnose a self-reinforcing error and justify one design over an alternative. Explain the baseline, held-out evaluation and limits in words.

**Transfer check.** For an unfamiliar study, name the supervision source, one assumption, one failure mode and an independent check. A verbal comparison suffices. No training run or additional project is required.

## Handoff

This is the final module. Revisit the relevant earlier maps to justify a method, measurement and claim for an independent research question. No additional module or required capstone is implied.

Previous · [Probabilistic Graphical Models](../15-probabilistic-graphical-models/00-module-map.md) · [Return to the roadmap](../../docs/course-roadmap.md)

# Module 10 — Trees and Ensembles

[Roadmap](../../docs/course-roadmap.md) · [Module index](../../docs/module-index.md) · [Syllabus](../../docs/syllabus.md) · [Coverage](../../docs/syllabus-coverage.md#module-10) · [Progress](../../progress.md)

**Part IV · Working knowledge** · 5 hours in the original plan · Detailed map with provisional chapter boundaries

## Learning objectives

- Implement a tree and a residual-fitting loop, then audit where two library fits differ.
- Trace the contribution of a split and a boosting stage to a prediction.
- Compare methods under matched evaluation and explain how importance can change with correlated predictors.

## Prerequisites and dependencies

02–04 — Use capacity, loss and held-out assessment. 06 — Design matched comparisons. The preceding kernel boundary is an optional comparison.

Use the Module 01 bootstrap and derivatives. Bagging uses resampling to build a predictor rather than an interval. Compare importance under Module 04 evaluation discipline.

Review as needed · [Module 01](../01-mathematical-foundations/00-module-map.md) · [Module 02](../02-generalization-and-model-fitting/00-module-map.md) · [Module 03](../03-linear-and-logistic-models/00-module-map.md) · [Module 04](../04-performance-estimation-and-metrics/00-module-map.md) · [Module 06](../06-experimental-design-and-measurement-validity/00-module-map.md)

## Chapter and subchapter plan

All subchapters are **Working knowledge**. Require the selected calculations and justifications below, practical interpretation and the specified implementations. Use the examples as models for separate exercises with worked answers.

| Chapter | Builds on | Practice available after this chapter |
|---|---|---|
| 01 · Choosing a split | Entry skills | — |
| 02 · Growing a usable tree | 01 | P1 |
| 03 · Averages of unstable trees | 02 | P4 |
| 04 · Sequential improvement | 02 | P2 |
| 05 · Tuning and combining predictors | 03, 04 | P3 |

### 01 · Choosing a split

Define what a leaf predicts before scoring candidate partitions.

#### 1.1 Tree representation and axis-parallel partitioning

Translate root-to-leaf decisions into axis-parallel regions.

#### 1.2 Entropy, information gain, gain ratio and the Gini index

Compare split criteria with uneven child sizes.

#### 1.3 ID3 and CART

Contrast ID3 attribute choices with binary CART splits.

#### 1.4 Regression trees

Choose regression leaf values and measure squared loss.

**Selected mathematics.** Compute entropy, Gini impurity and weighted gains. Derive the reduction in squared error from replacing a parent mean by child means. Explain the normalization in gain ratio.

**Planned worked example.** Compare a high-cardinality attribute and a binary threshold on a small mixed node.

**Independent exercise.** Construct a split that improves training purity without generalizing. Explain why gain ratio needs a nonzero denominator.

### 02 · Growing a usable tree

A locally attractive split needs a stopping and data policy.

#### 2.1 Continuous attributes and missing values

Handle continuous features, ties and missing values without consulting the test set.

#### 2.2 Pruning

Compare growth limits with pruning a fitted tree.

#### 2.3 Interpretability and instability

Trace interpretability and instability under small sample changes.

**Selected mathematics.** Evaluate a cost-complexity criterion for two subtrees. Interpret the penalty at which their preference switches.

**Planned worked example.** Sort repeated feature values, list valid thresholds and route a missing value under an explicit policy.

**Independent exercise.** Perturb a single row and compare the root split and leaf predictions. Explain the difference between a readable decision path and a stable explanation.

### 03 · Averages of unstable trees

Use the instability of one tree to motivate averaging across randomized fits.

#### 3.1 Bagging and the bootstrap

Reuse bootstrap sampling from Module 01 to train an ensemble.

#### 3.2 Out-of-bag error

Identify out-of-bag membership and limits of the internal estimate.

#### 3.3 Variance reduction by averaging and the pairwise-correlation limit

Compare independent errors with errors sharing a common component.

#### 3.4 Random forests and random feature subsets

Relate random feature subsets to diversity and individual tree quality.

#### 3.5 Variable importance by impurity and by permutation

Compare accumulated impurity decreases with score changes after permutation.

**Selected mathematics.** Derive the probability a row is omitted from a bootstrap sample and the variance of an average with equal pairwise correlation. Identify the limiting variance term.

**Planned worked example.** Mark out-of-bag predictions for four rows across three draws. Compute the average using only eligible trees.

**Independent exercise.** Diagnose a small ensemble in which an observation has no eligible prediction. Predict when more trees stop materially reducing variance.

### 04 · Sequential improvement

Contrast averaging independently fitted learners with fitting the next learner to current errors.

#### 4.1 AdaBoost as stagewise additive modelling

Track changing example weights and additive scores in AdaBoost.

#### 4.2 Gradient boosting as functional gradient descent

Connect functional gradient descent to fitting residuals for squared loss.

#### 4.3 XGBoost objective, split gain and shrinkage

Identify objective terms, split gain and shrinkage in XGBoost.

**Selected mathematics.** Derive the squared-loss negative gradient and trace the stagewise exponential-loss interpretation of AdaBoost. Read a second-order XGBoost leaf objective and compare candidate gains with regularization.

**Planned worked example.** Start with a constant prediction and compute two residual fits at a given shrinkage rate.

**Independent exercise.** Predict what changes if the learning rate is halved while the number of rounds stays fixed. Explain why a negative split gain matters.

### 05 · Tuning and combining predictors

Make all ensemble comparisons use the same evaluation boundary.

#### 5.1 Practical tuning

Tune depth, shrinkage and rounds without using final outcomes.

#### 5.2 Stacking

Separate base learner fits, out-of-fold predictions and the final combiner.

**Selected mathematics.** Trace dimensions and held-out membership of the prediction matrix used for stacking. Apply Module 04 split discipline rather than deriving cross-validation again.

**Planned worked example.** Fill a two-column prediction table from three folds and label the model responsible for each entry.

**Independent exercise.** Repair a stack built from in-sample predictions. Specify comparable search budgets and a final evaluation policy.

## Practical work and verification

Use a reproducible notebook for the following tasks. Keep the data source, settings, split identifiers where applicable, seeds and package versions with the results. Run from a fresh kernel. [Course implementation rules](../../docs/course-roadmap.md#implementation-rules) apply. For every from-scratch implementation, assert agreement with a trusted library under matched conventions and explain numerical tolerances.

### P1 CART from scratch

**After chapter 02.** Implement a numeric CART regression tree for the shared squared-loss benchmark. Include a classification split calculation in the paper exercises. Specify leaf size, stopping, ties and the missing-data policy.

**Verification.** Compare a unique best threshold, leaf means and predictions with a matched scikit-learn decision tree. Test constant responses, repeated values and an unsplittable node.

### P2 Squared-loss boosting from scratch

**After chapter 04.** Start at the training mean and fit the CART implementation to successive residuals. Apply a fixed shrinkage factor and save stage predictions.

**Verification.** Assert first-step and multi-stage agreement with scikit-learn gradient boosting under matched initialization and tree settings on a tie-free example.

### P3 One common benchmark

**After chapter 05.** On one documented tabular regression dataset, evaluate both custom implementations against scikit-learn trees and boosting and an XGBoost baseline with the same splits, metric and tuning effort.

**Verification.** Log seeds, search spaces and all settings. Check prediction alignment and metric parity. Separate exact matched-implementation tests from comparisons of differently regularized models.

### P4 Importance comparison

**After chapter 03.** Use common features and the same fitted forest to contrast impurity scores with repeated held-out permutation scores. Include a correlated feature pair.

**Verification.** Match the permutation score decrease to a hand-checked shuffle. Compare with scikit-learn results and report variability and the direction of the scoring function.

## Visualization plan

**Static.** Show how one split changes the partition and how successive fitted trees change residuals on fixed observations.

Step-through animation of boosting after chapter 4. Fix the training observations, shrinkage and axes. Advance by one tree and pair the accumulated fit with the residuals supplied to the next stage.

Use the [visual QA checks](../../docs/technical-standards.md#visual-qa) for each planned figure. Preserve the comparison in Markdown even when the controls are unavailable.

## Research connection

Do prompt length or formatting features predict a judge score through shortcuts? Distinguish predictive importance from causal influence.

## Mastery assessment

Compute candidate gains, inspect a pruning choice and explain one disagreement in feature rankings. Deliver tested code and a benchmark table comparing both implementations with scikit-learn and XGBoost, including settings and limitations.

**Transfer check.** On a held-out tabular task, reproduce one split and one boosting update, explain a benchmark discrepancy and reconcile two importance measures without making a causal claim.

## Handoff

Contrast combining predictors with explaining a data distribution through hidden mixture membership.

Previous · [Kernel Methods and Support Vector Machines](../09-kernel-methods-and-svm/00-module-map.md) · Next · [Probabilistic Models and Latent Variables](../11-probabilistic-models-and-latent-variables/00-module-map.md)

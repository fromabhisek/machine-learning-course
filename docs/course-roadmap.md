# Course roadmap

[Module index](module-index.md) · [Syllabus](syllabus.md) · [Progress tracker](../progress.md)

The course builds toward independent empirical research in machine learning, especially language-model reasoning, safety, security, robustness and evaluation. A recurring question connects the five parts. **If a model scores better on a reasoning benchmark, what evidence would make the improvement credible?**

Follow the modules in order. Each map names the earlier concepts it uses directly. A handoff describes how to reuse an idea or result. It does not require the next method to depend mathematically on every earlier method.

## Part I — Core Toolkit

[01 Mathematical Foundations](../textbook/01-mathematical-foundations/00-module-map.md) → [02 Generalization and Model Fitting](../textbook/02-generalization-and-model-fitting/00-module-map.md) → [03 Linear and Logistic Models](../textbook/03-linear-and-logistic-models/00-module-map.md)

**Deep.** Start with what can be recovered from measurements. Learn to distinguish optimization of a training objective from performance on new examples. Then make that distinction concrete with linear models and probes.

**Handoff.** Bring a fitted rule, the exact split decisions and predictions on reserved observations. State what a probe can establish about information in a representation.

## Part II — Measurement and Empirical Inference

[04 Performance Estimation and Metrics](../textbook/04-performance-estimation-and-metrics/00-module-map.md) → [05 Uncertainty, Calibration and Conformal Prediction](../textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) → [06 Experimental Design and Measurement Validity](../textbook/06-experimental-design-and-measurement-validity/00-module-map.md)

**Deep.** Decide which observations are genuinely new and which metric answers the question. Quantify variation, check reported probabilities and plan a comparison with an independently assessed measurement process.

**Handoff.** Bring a defined comparison, the independent sampling unit, uncertainty estimates and evidence about the judge. List what could still explain the measured difference.

## Part III — Causality and Distribution Shift

[07 Causal Inference and Mediation](../textbook/07-causal-inference-and-mediation/00-module-map.md) → [08 Distribution Shift and Robustness](../textbook/08-distribution-shift-and-robustness/00-module-map.md)

**Deep.** Distinguish an observational difference from an intervention effect. Then ask which assumptions survive when the prompts, labels or mechanisms change. A causal interpretation and a robust prediction require different evidence.

**Handoff.** Bring a statement of the assumptions, a controlled shift and a failure case. Reuse the evaluation design when comparing alternative methods.

## Part IV — Methods at Working Depth

[09 Kernel Methods and SVM](../textbook/09-kernel-methods-and-svm/00-module-map.md) → [10 Trees and Ensembles](../textbook/10-trees-and-ensembles/00-module-map.md) → [11 Probabilistic Models and Latent Variables](../textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) → [12 Dimensionality Reduction and Representation Analysis](../textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) → [13 Clustering](../textbook/13-clustering/00-module-map.md)

**Working knowledge.** Compare margin-based and partition-based predictors, then examine probabilistic explanations and latent structure. Measure what changed under a representation transformation before interpreting a group of examples as a recurring failure pattern.

**Handoff.** Bring a method comparison that names the settings, assumptions, reference checks and observed instabilities. Distinguish exploratory structure from an independently tested claim.

## Part V — Reference Topics

[14 Statistical Learning Theory](../textbook/14-statistical-learning-theory/00-module-map.md) → [15 Probabilistic Graphical Models](../textbook/15-probabilistic-graphical-models/00-module-map.md) → [16 Learning Beyond Full Supervision](../textbook/16-learning-beyond-full-supervision/00-module-map.md)

**Recognize.** Read a learning guarantee, identify a graph's independence assumptions and trace the origin of supervision. These are complementary ways to question a paper's claims. A theory proof or a new implementation is unnecessary at this depth unless required by a later dependency or examination.

**Course endpoint.** Return to the benchmark question. Identify the source of the labels, the comparison, the evidence for generalization and the limits of the conclusion. This is a way to connect the modules, with no additional graded project.

## How to interpret the plans

- **Scope.** The syllabus specifies required topics, depth and practical work. The detailed Module 1 map retains the learner-approved extensions. Later maps separate syllabus coverage from suggested sequencing, checks and applications. Chapter boundaries and notebook organization may change while preserving coverage.
- **Revisiting ideas.** Module 1 supplies estimator and solver foundations. Module 3 applies coordinate descent to Lasso, Module 5 studies interval and coverage behavior, and Module 11 uses conjugacy in probabilistic models. Module 2 develops generalization intuitively and empirically. Module 14 revisits its theoretical claims at recognition depth.
- **Depth and practice.** Modules 9–13 retain all specified implementation requirements, including from-scratch work in Modules 10 and 13. Modules 14–16 use interpretation exercises without mandatory new code. Planned visuals address a particular learning difficulty and remain subject to [visual QA](technical-standards.md#visual-qa).
- **Review.** Advance by demonstrated mastery at the learner's pace. Original hours are historical estimates. A map is a plan. Apply the [chapter review gate](technical-standards.md#chapter-review-gate) and record explicit learner approval before starting each subsequent chapter.

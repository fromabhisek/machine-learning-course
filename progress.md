# Course Progress

Last updated: 2026-12-27

## Overall status

- [x] Local Git repository created
- [x] Repository structure created
- [x] Syllabus recorded
- [x] Learning goal recorded
- [x] Teaching philosophy recorded
- [x] Mental-visualization principle recorded
- [x] Depth levels recorded
- [x] Chapter design standard recorded
- [x] Technical stack and verification standards recorded
- [x] Repository and specification audited
- [x] Module 1 map created
- [x] Module 1 map approved by learner
- [x] Follow-up coverage check completed
- [x] Module 1 chapter drafting started
- [ ] Module 1 reviewed
- [ ] Module 1 notebooks completed
- [ ] Module 1 exercises and solutions completed

## Repository audit · 2026-12-26

- Read the README, charter, syllabus, technical standards and tracker in full. All 12 directories in the README exist locally. Git omits empty directories on a fresh clone. The extra `references/` directory is empty and undocumented.
- The five parts cover 16 sequential modules. The tracker matches their order and names (SVM is expanded in Module 9). All were unstarted at audit. No existing lessons or practical work needed migration.
- The charter records the research goal, teaching sequence, depth, mastery and verification criteria. The syllabus assigns depth by module and leaves the subtopics and proof selection to the map.
- The standards allow optional PDF export. The current instruction rules it out. Markdown is canonical and notebooks are for practice.

## Module 1 · Follow-up coverage check

The learner approved the audit and map. The original map named bias and variance and partially covered limit laws. The remaining requested details are now explicit at Deep depth. These entries track planned coverage, not completed lessons.

- 9.3–9.5 cover estimator bias, variance and consistency, Markov, Chebyshev and Hoeffding inequalities, weak and strong laws of large numbers and the central limit theorem.
- 9.6–9.8 cover bootstrap, exponential families, sufficient statistics, MAP estimation and conjugate priors.
- 12.5 and 13.6 cover subgradients and proximal operators. 13.5 covers Newton and quasi-Newton methods. 13.7 covers coordinate descent.
- Labs B and C include corresponding derivations, experiments and checks. Modules 3, 5 and 11 retain their applications.

## Chapter 01 · Approved

- [x] [From numbers to vectors](textbook/01-mathematical-foundations/01-from-numbers-to-vectors.md) drafted with ten exercises and a mastery checklist.
- [x] [Worked solutions](solutions/01-mathematical-foundations/01-from-numbers-to-vectors.md) written.
- [x] [Vector practice](notebooks/01-mathematical-foundations/01-vector-practice.ipynb) validated and executed from a fresh kernel. The notebook is saved without outputs for prediction-first practice.
- [x] All eight Python blocks across the chapter and solutions ran in sequence. Python 3.12.15 and NumPy 2.5.5 reproduced the hand calculations and checked zero, nonfinite, extreme and mismatched inputs. The examples are deterministic.
- [x] Completed learner-review revisions. Added learning objectives, three pause points and scope limits. Aligned the chapter, notebook and worked solution on finite inputs and zero vectors.
- [x] Before the visual review, verified eight regression tests, ten notebook code cells in a fresh kernel, eight Python blocks and the Markdown links. The tests cover empty input, NaN, both infinities, zero, ordinary, very large and very small finite vectors.
- [x] Reviewed the four tables. The opening and closing tables distinguish averages from geometric comparisons and now label their units. The arithmetic and glossary tables pair unfamiliar notation with a calculation or quick check.
- [x] Replaced the text sketch with an [equal-scale triangle](visualizations/01-mathematical-foundations/vector-length.svg) to distinguish coordinate sum from direct length. The notebook slider isolates how angle changes cosine and tip distance. Both explanations work without graphics.
- [x] Ran all 11 code cells in a fresh kernel and inspected the rendered triangle and all six slider presets. All 15 tests passed, including seven geometry and layout checks. Rebuild the SVG and compatibility PNG by running [vector_figures.py](visualizations/01-mathematical-foundations/vector_figures.py) with Matplotlib. The slider also needs ipywidgets. Verified with Matplotlib 3.11.2 and ipywidgets 8.1.9.
- [x] Applied the course media policy. Inspected the SVG in a rendered Markdown preview and the six notebook slider states. Verified state-specific alt text in the notebook image metadata. The PNG remains available for compatibility.
- [x] Revalidated Chapter 01 on 2026-12-27 at `d3d1b27`. All 16 repository tests passed. The eight Python examples matched the notebook, and all 11 notebook code cells ran in a fresh kernel. Both diagram files and all six slider renders matched the previously inspected versions. The slider alt text matched each selected angle.
- [x] Learner approved revised Chapter 01 and authorized Chapter 02 on 2026-12-27.

## Chapter 02 · Linear maps and systems

- [x] Confirmed scope against sections 2.1–2.5 of the approved module map.
- [x] Reviewed [Chapter 02](textbook/01-mathematical-foundations/02-linear-maps-and-systems.md) against sections 2.1–2.5 and matched its twelve exercises to the [worked solutions](solutions/01-mathematical-foundations/02-linear-maps-and-systems.md).
- [x] Ran all seven [practice notebook](notebooks/01-mathematical-foundations/02-linear-maps-and-systems.ipynb) code cells in a fresh kernel. The exact example retained rank 2 when rounding reduced the stored matrix to rank 1.
- [x] Rendered and inspected the [area comparison](visualizations/01-mathematical-foundations/area-comparison.svg) in Markdown. Rebuild with [linear_maps.py](visualizations/01-mathematical-foundations/linear_maps.py). A static comparison keeps all three outcomes visible together.
- [x] Verified the six textbook Python blocks and all 32 repository tests, including exact elimination, sensitivity, basis extension and diagram geometry.
- [ ] Learner approval of Chapter 02. Chapter 03 remains unstarted.

## Module tracker

| # | Module | Status | Notes |
|---:|---|---|---|
| 1 | Mathematical Foundations | Theory drafted | [Approved map](textbook/01-mathematical-foundations/00-module-map.md) · Chapter 01 approved, Chapter 02 awaiting review |
| 2 | Generalization and Model Fitting | Not started | |
| 3 | Linear and Logistic Models | Not started | |
| 4 | Performance Estimation and Metrics | Not started | |
| 5 | Uncertainty, Calibration and Conformal Prediction | Not started | |
| 6 | Experimental Design and Measurement Validity | Not started | |
| 7 | Causal Inference and Mediation | Not started | |
| 8 | Distribution Shift and Robustness | Not started | |
| 9 | Kernel Methods and Support Vector Machines | Not started | |
| 10 | Trees and Ensembles | Not started | |
| 11 | Probabilistic Models and Latent Variables | Not started | |
| 12 | Dimensionality Reduction and Representation Analysis | Not started | |
| 13 | Clustering | Not started | |
| 14 | Statistical Learning Theory | Not started | |
| 15 | Probabilistic Graphical Models | Not started | |
| 16 | Learning Beyond Full Supervision | Not started | |

## Progress states

`Not started → Map created → Theory drafted → Notebook drafted → Exercises drafted → Verified → Reviewed → Complete`

## Decisions recorded

- English-only material is sufficient.
- Study is sequential; no timeline is imposed.
- The learner decides weekly hours.
- Quality and mastery are the sole production priorities.
- Visualizations are selective; animation and video are used only when they teach change or process better than static material.

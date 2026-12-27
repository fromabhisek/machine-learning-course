# Course Progress

Last updated: 2026-12-27

[Course roadmap](docs/course-roadmap.md) · [Module index](docs/module-index.md) · [Syllabus](docs/syllabus.md) · [Coverage table](docs/syllabus-coverage.md)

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

The learner approved the audit and map. The first map named bias and variance and partially covered limit laws. The remaining requested details are now explicit at Deep depth. These entries track planned coverage, not completed lessons.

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
- [x] Learner approved Chapter 02 on 2026-12-27.

## Course architecture review

- [x] Preserved the detailed Module 1 map and created provisional maps for Modules 2–16. Map creation records planning only. No later chapter has been drafted.
- [x] The first architecture audit checked all 16 modules against the condensed syllabus available at the time. Each map appears once in order in the roadmap, index, syllabus and tracker. All 217 links across 28 Markdown files and two notebooks resolved. All 32 repository tests passed.
- [x] Compared the [original 63 lines](docs/syllabus-source.md) with the earlier syllabus, roadmap, index and all 16 maps. Restored the complete [canonical syllabus](docs/syllabus.md) and mapped the original topics and practical work in the [coverage table](docs/syllabus-coverage.md). These records describe planned coverage, not completed teaching.
- [x] Restored the full Module 9 title and library-only boundary, the reference assertion rule and the practical distinctions in Modules 10–16. In Module 13 only k-means explicitly requires a from-scratch implementation. The original permits optional practice in Modules 14 and 15 and assigns none in Module 16.
- [x] Verified all 63 original lines in order and all 254 coverage rows (212 topic clauses and 42 practical clauses, including optional and no-practical entries). Checked 590 links across 30 Markdown files and two notebooks. All 32 tests passed. Approved Chapters 01 and 02 are unchanged.
- [x] Expanded Modules 2–16 into detailed plans. Each sequence is provisional. The [coverage table](docs/syllabus-coverage.md) now links individual subchapters and practical tasks, including split requirements.
- [x] Reviewed ordering and scope. In Module 02 the bias–variance study follows decomposition and the sweep follows regularization. Module 06 starts experiment logging before comparisons. Module 07 introduces separation before adjustment. Module 14 revisits the Module 02 curves for interpretation only.
- [x] Cross-checked the canonical syllabus against all 63 source lines. Verified all 254 coverage rows, including ten compound requirements split across two subchapters each. Modules 2–16 plan 73 chapters, 190 subchapters, 36 required practical tasks and two optional tasks. Module 16 has no practical. These counts exclude Module 1.
- [x] Checked prerequisite order and practical placement, verified 662 links across 30 Markdown files and two notebooks, and passed all 32 repository tests. The Module 1 map and approved chapters are unchanged.
- [x] Learner approved the complete architecture and expanded maps for all 16 modules on 2026-12-27 and authorized Module 1, Chapter 03.

## Chapter 03 · Projection and least squares

- [x] Confirmed sections 3.1–3.4, the projection diagram and the normal-equations portion of Lab A against the approved map.
- [x] Drafted the projection proof, generated the right-triangle diagram and implemented the normal-equation solver.
- [x] Drafted [Chapter 03](textbook/01-mathematical-foundations/03-projection-and-least-squares.md), including the conditioning proof, twelve exercises, [worked solutions](solutions/01-mathematical-foundations/03-projection-and-least-squares.md), revision sheet and mastery checklist.
- [x] Built and ran [Lab A, Chapter 03](notebooks/01-mathematical-foundations/01-least-squares.ipynb) and added solver tests. QR and SVD comparisons remain scheduled for Chapters 04 and 05.
- [x] Reviewed the Deep objectives, assumptions, proofs and all twelve exercise–solution pairs. Ran seven chapter examples and one solution example in reading order. All 355 math expressions rendered with KaTeX.
- [x] Ran all ten notebook code cells in a fresh Python 3.12.15 kernel with NumPy 2.5.5. Confirmed the hand fit, the squared condition number example and loss of the normal matrix pivot at separation 1e−8 while the original design retained rank two.
- [x] Regenerated the SVG twice with identical hashes and inspected its rendered Markdown context. Verified axes, equal scale, labels, endpoints, right angle, squared lengths, alt text and caption. A single fixed triangle shows both candidates. Animation and widget checks are inapplicable. Lab output is numerical.
- [x] Passed 51 repository tests, checked 679 links across 35 Markdown files and notebooks, and passed the whitespace check. No unresolved chapter issues.
- [x] Learner approved Chapter 03 on 2026-12-27 and authorized Chapter 04.

## Chapter 04 · Orthogonal bases and QR

- [x] Confirmed sections 4.1–4.4 and the QR portion of Lab A against the approved map.
- [x] Drafted the coordinate and factorization proofs, worked the tall example and implemented modified Gram–Schmidt and back substitution.
- [x] Drafted [Chapter 04](textbook/01-mathematical-foundations/04-orthogonal-bases-and-qr.md), twelve exercises and [worked solutions](solutions/01-mathematical-foundations/04-orthogonal-bases-and-qr.md). Extended [Lab A](notebooks/01-mathematical-foundations/01-least-squares.ipynb) with QR comparisons and a separate three-column orthogonality experiment. The SVD comparison remains scheduled for 05.
- [x] Reviewed the Deep objectives, derivations, rank assumptions, numerical limitations and all twelve exercise–solution pairs. Ran the eight chapter examples and one solution example in order. Verified 321 math expressions with KaTeX.
- [x] Ran all 13 Lab A code cells in a fresh Python 3.12.15 kernel with NumPy 2.5.5. Verified the original 19 cells were preserved. At separation 1e−8 the three-column experiment gave orthogonality errors of 0.707 for classical and 1.15e−8 for modified Gram–Schmidt despite small reconstruction errors.
- [x] Inspected numerical output. No new visual was needed for 04. The worked subtractions and numerical comparisons show the differences directly, so figure, animation and widget checks do not apply.
- [x] Passed 77 repository tests, including NumPy reference checks, dimension and rank diagnostics and rounding cases. Checked 694 links across 37 Markdown files and notebooks and passed the whitespace check. No outstanding technical issues.
- [ ] Learner review and approval of Chapter 04. Chapter 05 remains unstarted.

## Module tracker

| # | Module | Status | Notes |
|---:|---|---|---|
| 1 | [Mathematical Foundations](textbook/01-mathematical-foundations/00-module-map.md) | Theory drafted | Chapters 01–03 approved. Chapter 04 verified, awaiting learner review. |
| 2 | [Generalization and Model Fitting](textbook/02-generalization-and-model-fitting/00-module-map.md) | Map created | Detailed plan · 6 chapters, 15 subchapters · map approved |
| 3 | [Linear and Logistic Models](textbook/03-linear-and-logistic-models/00-module-map.md) | Map created | Detailed plan · 6 chapters, 13 subchapters · map approved |
| 4 | [Performance Estimation and Metrics](textbook/04-performance-estimation-and-metrics/00-module-map.md) | Map created | Detailed plan · 6 chapters, 19 subchapters · map approved |
| 5 | [Uncertainty, Calibration and Conformal Prediction](textbook/05-uncertainty-calibration-and-conformal-prediction/00-module-map.md) | Map created | Detailed plan · 6 chapters, 17 subchapters · map approved |
| 6 | [Experimental Design and Measurement Validity](textbook/06-experimental-design-and-measurement-validity/00-module-map.md) | Map created | Detailed plan · 5 chapters, 15 subchapters · map approved |
| 7 | [Causal Inference and Mediation](textbook/07-causal-inference-and-mediation/00-module-map.md) | Map created | Detailed plan · 5 chapters, 15 subchapters · map approved |
| 8 | [Distribution Shift and Robustness](textbook/08-distribution-shift-and-robustness/00-module-map.md) | Map created | Detailed plan · 5 chapters, 12 subchapters · map approved |
| 9 | [Kernel Methods and Support Vector Machines](textbook/09-kernel-methods-and-svm/00-module-map.md) | Map created | Detailed plan · 4 chapters, 10 subchapters · map approved |
| 10 | [Trees and Ensembles](textbook/10-trees-and-ensembles/00-module-map.md) | Map created | Detailed plan · 5 chapters, 17 subchapters · map approved |
| 11 | [Probabilistic Models and Latent Variables](textbook/11-probabilistic-models-and-latent-variables/00-module-map.md) | Map created | Detailed plan · 5 chapters, 12 subchapters · map approved |
| 12 | [Dimensionality Reduction and Representation Analysis](textbook/12-dimensionality-reduction-and-representation-analysis/00-module-map.md) | Map created | Detailed plan · 4 chapters, 11 subchapters · map approved |
| 13 | [Clustering](textbook/13-clustering/00-module-map.md) | Map created | Detailed plan · 4 chapters, 7 subchapters · map approved |
| 14 | [Statistical Learning Theory](textbook/14-statistical-learning-theory/00-module-map.md) | Map created | Detailed plan · 4 chapters, 11 subchapters · map approved |
| 15 | [Probabilistic Graphical Models](textbook/15-probabilistic-graphical-models/00-module-map.md) | Map created | Detailed plan · 4 chapters, 9 subchapters · map approved |
| 16 | [Learning Beyond Full Supervision](textbook/16-learning-beyond-full-supervision/00-module-map.md) | Map created | Detailed plan · 4 chapters, 7 subchapters · map approved |

## Progress states

`Not started → Map created → Theory drafted → Notebook drafted → Exercises drafted → Verified → Reviewed → Complete`

## Decisions recorded

- English-only material is sufficient.
- Study is sequential; no timeline is imposed.
- The learner decides weekly hours.
- Quality and mastery are the sole production priorities.
- Visualizations are selective; animation and video are used only when they teach change or process better than static material.

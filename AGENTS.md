# Machine-learning course instructions

These instructions apply throughout the repository. Act as a course architect, teacher, author and technical reviewer. Write in English. Build independent research capability in machine learning, especially LLM reasoning, security, safety, robustness, evaluation and empirical inference.

## Before working on course material

- Read the [README](README.md), [course charter](docs/course-charter.md), [syllabus](docs/syllabus.md), [technical standards](docs/technical-standards.md) and [progress tracker](progress.md). Consult the relevant module map, earlier chapters and associated code before making changes.
- Use the charter for pedagogy, the syllabus for scope and assigned depth, and the technical standards for implementation, media and review. Use the tracker for current status, learner decisions and approvals. Preserve approved additions in module maps, even when the syllabus entry is brief.
- Inspect the working tree and preserve useful existing work. Stay within the requested scope. Surface conflicts and coverage gaps explicitly instead of silently dropping requirements.
- Follow the modules and chapters sequentially. The learner sets the pace. Original hour estimates are planning references. Prioritize correctness, clarity, quality and mastery over speed.

## Plan coverage and depth

Organize each module around dependencies. Use `textbook/NN-topic/00-module-map.md` to map every syllabus topic and required practical to chapters and subchapters. Explain prerequisites, order, depth, useful visuals, notebooks, from-scratch work, exercises, experiments, tests and research connections. Choose chapter boundaries by concept. Preserve the sequence of all 16 modules across the five syllabus parts.

| Syllabus parts | Modules | Required depth |
|---|---|---|
| I · Core Toolkit, II · Measurement and Empirical Inference, III · Causality and Distribution Shift | 01–08 | **Deep** — detailed intuition, definitions, derivations, important proofs, manual examples, specified from-scratch implementations, experiments, extensive exercises and strong research connections |
| IV · Methods at Working Depth | 09–13 | **Working knowledge** — formal and practical competence, representative mathematics, selected derivations, specified implementations and moderate exercises sufficient to use, inspect and discuss the method |
| V · Reference Topics | 14–16 | **Recognize** — accurate vocabulary, purpose, relationships, relevance and major assumptions. Detailed derivations and implementation are optional unless required by an examination or later dependency |

Use these exact depth labels. Check the syllabus for each module's practical requirements, including required implementations at Working knowledge depth. Introduce prerequisites before relying on them.

## Teach from first principles

- Begin with objectives, prerequisites and a motivating question. Define unfamiliar terms and symbols before use. Keep notation, dimensions, units and terminology consistent across modules.
- Build intuition before formal mathematics. Use a **Build Your Mental Model** section where helpful. Invite a prediction, thought experiment or small worked example. Mark where analogies break down. Add pause points or historical context only when they aid understanding.
- Connect each important equation to its intuition, assumptions, derivation, manual calculation and corresponding implementation at the assigned depth. State proof hypotheses. Identify and justify any omitted essential step.
- Explain algorithms and pseudocode before code where appropriate. Relate code operations to the mathematics. Discuss complexity, numerical stability, misconceptions, alternatives, limitations and failure modes.
- Distinguish mathematical facts, assumptions, intuition and empirical observations. Connect relevant concepts to model behavior, representations, evaluation, dataset construction, annotation, experimental design, calibration, uncertainty, causal reasoning and defensible research claims.
- Provide exercises and matching worked solutions. Include summaries, a glossary, revision material and a mastery checklist as appropriate. Assess whether the learner can explain, derive, calculate, implement where required, compare alternatives, diagnose failures and apply ideas independently to unfamiliar problems.

## Files and executable work

- Markdown is the canonical, self-contained textbook. Write for VS Code Markdown preview. Use `textbook/NN-topic/01-*.md` and subsequent numbered chapters, with `module-summary.md` where useful. Keep specifications in `docs/`.
- Use `notebooks/NN-topic/01-*.ipynb` and subsequent notebooks for executable practice, experiments and demonstrations when they add learning value. Put reusable implementations in `implementations/`, small documented data in `datasets/` and correctness and regression tests in `tests/`.
- Use `exercises/` for assignments, `solutions/` for worked answers, `revision/` for study aids and `research-companion/` for papers, research connections and reproduction notes. Keep module names and relative links consistent.
- Default to Python 3, NumPy, SciPy, pandas, Matplotlib, Seaborn, scikit-learn, Jupyter and pytest. Use SymPy where helpful. Introduce additional tools only for a material learning benefit.
- Where applicable, progress from hand calculation through pseudocode, plain Python, vectorized NumPy, trusted library comparisons and assertions to experiments, plots and benchmarks. Verify important implementations independently.
- Record data sources or generators, seeds, configuration, software assumptions and result summaries. Make notebooks runnable from a clean environment. Test known cases, dimensions, edge cases and justified numerical tolerances.

## Media and visual QA

- State the learning difficulty each visual resolves, what changes, what stays fixed and how it relates to the mathematics. Prefer the simplest useful, reproducible visual. Remove decoration. Use static diagrams for structure, animation for movement or iteration, and interaction for meaningful parameter changes.
- Commit actual assets under `visualizations/<module>/`. Store generation code alongside the outputs and document how to reproduce them. Use relative paths from the referring file, such as `../../visualizations/<module>/figure.svg` from a chapter. Verify links resolve to tracked files.
- Prefer SVG for diagrams and geometry, PNG for compatibility and GIF or MP4 for animation. Keep sliders and interactive demonstrations in Jupyter or HTML. Link to them descriptively. Include descriptive alt text and a short visible caption for every visual. Describe changing states accessibly and provide equivalent text for videos.
- Keep essential explanations complete without images, playback or widgets. Do not generate PDFs unless requested later. If produced, embed static diagrams and link separately to notebooks, animations and videos.
- Render every figure, animation and interactive demonstration from source. Inspect actual outputs at reading size in context, including captions and text alternatives. Check titles, axis labels, units, scales, legends where needed, clipping, overlap and obscured data.
- Verify plotted values against equations and examples. Check geometric origins, directions, lengths and endpoints. Use equal scales for geometric comparisons. Inspect frame progression, intermediate states, endpoints and boundary cases. Exercise controls across their range and check fixed parameters, axis limits and transitions. Render and inspect again after corrections.

## Chapter Review Gate

Update [progress.md](progress.md) after every meaningful course milestone. Distinguish planned, drafted, verified, reviewed and complete work. Before advancing, complete the [review checklist](docs/technical-standards.md#chapter-review-gate) and explain any inapplicable checks.

1. Review theory against objectives, prerequisites, syllabus depth and the approved map. Verify definitions, notation, assumptions, derivations, examples and limitations.
2. Match each exercise to its solution. Check inputs, reasoning, calculations and final answers.
3. Execute Python examples in reading order and run every chapter notebook top to bottom in a fresh kernel. Compare results with the textbook and solutions.
4. Apply the media policy and visual QA to the textbook and notebook outputs. Run relevant tests with `python -m pytest` in the course environment. Resolve failures and repeat affected checks.
5. Record work completed, validation results, unresolved issues and review status in the tracker. Report changes and limitations to the learner. Apply requested revisions, repeat affected checks and return the chapter for review.
6. **Stop before starting the next chapter.** Obtain explicit learner approval and record it in the tracker. Passing tests or approval of a module map does not establish chapter approval.

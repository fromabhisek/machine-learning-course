# Technical Standards

## Tooling

The default practical stack is Python 3, NumPy, SciPy, pandas, Matplotlib, Seaborn, scikit-learn, SymPy where useful, Jupyter and pytest. Additional tools will be introduced only when they materially improve a lesson.

## Implementation levels

Where appropriate, a method is taught through:

1. manual calculation
2. algorithm and pseudocode
3. plain Python for core logic
4. vectorized NumPy
5. reference-library usage
6. assertions and comparison against the reference
7. experiments, plots and benchmarks

## Reproducibility

Experiments should record random seeds, configuration, data source, software assumptions and result summaries. Notebooks should run from a clean environment whenever practical. Tests should cover simple cases, dimensions, edge cases and numerical tolerances.

## File convention

Each module may contain:

```text
textbook/NN-topic/
├── 00-module-map.md
├── 01-*.md
├── 02-*.md
└── module-summary.md

notebooks/NN-topic/
├── 01-*.ipynb
└── 02-*.ipynb
```

The exact chapter split will follow the concepts and dependencies; it will not be forced to match a fixed number of files.

## Reading-format policy

Markdown remains the authoritative and sufficient reading format. The material will be written for comfortable viewing in VS Code's Markdown preview. PDFs are optional and will not be generated unless they become useful later.

## Visual QA

- State the learning difficulty each visual resolves. Remove visuals that add no explanatory value. Keep the Markdown explanation sufficient when the visual is unavailable.
- Render every figure, animation and interactive demonstration from its source. Inspect the rendered output at the intended reading size, including the Markdown preview or notebook where it appears.
- Give each graph a meaningful title or caption. Label axes, include units where applicable, choose readable scales and add a legend when needed. Check for clipping, overlapping labels and obscured data.
- Compare the plotted values and geometry with the equations and worked examples. Verify vector origins, directions, lengths and endpoints. Use equal axis scales when comparing geometric lengths or angles.
- For animations and interactions, state what changes and what stays fixed. Inspect frame progression, endpoints, intermediate states and relevant boundary cases. Exercise controls across their range. Verify each transition against the equations, keep fixed parameters unchanged and check that axis limits preserve the intended comparison throughout.
- After a correction, render and inspect the affected outputs again.

## Chapter Review Gate

Complete this checklist before starting the next chapter. Record why any inapplicable check was skipped.

- [ ] Review the theory against the syllabus, assigned depth and chapter objectives. Check prerequisites, definitions, notation, derivations, assumptions, examples and limitations.
- [ ] Match each exercise to its worked solution. Verify the inputs, reasoning, calculations and final answer against the question.
- [ ] Run every chapter notebook from a fresh kernel, top to bottom. Execute the Python examples in reading order and compare the results with the text and solutions.
- [ ] Apply the [Visual QA](#visual-qa) checks to all chapter visuals, including notebook outputs.
- [ ] Run the relevant tests, including reference comparisons, edge cases and numerical tolerances. Resolve failures and repeat affected checks.
- [ ] Update [progress.md](../progress.md) with the completed work, validation results, outstanding issues and review status.
- [ ] Obtain and record explicit learner approval in the tracker before starting the next chapter. If revisions are requested, apply them, repeat the affected checks and return the chapter for approval.

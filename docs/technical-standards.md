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

## Export policy

Markdown remains authoritative. PDFs are produced only after the relevant Markdown is reviewed, so the PDF cannot silently become a divergent version of the course.

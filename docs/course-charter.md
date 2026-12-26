# Course Charter

## Learning goal

Become independently capable of understanding, deriving, implementing, evaluating and critically applying machine-learning methods, with particular relevance to LLM reasoning, security, safety and empirical research.

The target is not formula memorization or library-only familiarity. For an important concept, mastery means being able to:

1. Explain it in simple language.
2. Build a mental model of what is happening.
3. Interpret its mathematical formulation.
4. Derive important results where appropriate.
5. Work through a small example manually.
6. Implement it independently when required.
7. Compare it with alternatives.
8. Identify assumptions, limitations and failure modes.
9. Apply it to an unfamiliar problem.

## Teaching philosophy

The material should explain like an exceptional school teacher, develop mathematics like a university professor, teach implementation like an experienced engineer, and cultivate critical thinking like a research supervisor.

Beginner-friendly means that the explanation is accessible; it does not mean that the subject is made academically shallow. Every essential idea should eventually be expressed precisely.

## Mental-model principle

Learning should progress from imagination to formal mastery:

```text
Imagine it → visualize it → understand the intuition → express it mathematically
→ derive it → implement it → experiment with it → explain and apply it independently
```

Each major concept should include a `Build Your Mental Model` section when useful. This may contain guided imagination, a geometric or probabilistic interpretation, a thought experiment, a prediction before calculation, and an explanation of where an analogy stops being accurate.

## Visualization principle

Visualization is a tool, not a decoration. Use the smallest useful visual that resolves a specific cognitive difficulty.

- Static diagrams are preferred for structure, relationships and objects.
- Animation is preferred for change, movement, iteration and transformation over time.
- Interactive simulations are preferred when changing a parameter teaches something important.
- Short videos or GIFs may be included when they explain a multi-stage process particularly well.
- Reproducible, purpose-built visualizations are preferred over generic external media.
- No visual is forced into a topic where prose, mathematics or code is clearer.
- Every visual must state what changes, what remains fixed, and how it relates to the mathematics.

## Depth levels

The syllabus assigns three depth levels.

### Deep

Detailed intuition, formal definitions, derivations, important proofs, manual examples, from-scratch implementation where specified, experiments, assumptions, limitations, extensive exercises and strong research connections.

### Working knowledge

Clear intuition and formal understanding, representative mathematics, practical use, selected derivations, relevant assumptions and limitations, moderate exercises and implementation where specified. Depth is sufficient to use, inspect and discuss the method competently.

### Recognize

Accurate high-level understanding, vocabulary, purpose, relationships, major assumptions and when the method is relevant. Detailed derivations and implementation are optional unless needed for a course examination or later dependency.

## Chapter design standard

Each chapter should use the components that genuinely help the topic:

- learning objectives and prerequisites
- motivation and historical context where useful
- mental model and intuitive explanation
- visual explanation where useful
- notation and formal definitions
- derivations and proofs at the assigned depth
- worked numerical examples
- algorithm and pseudocode
- implementation and code explanation
- complexity and numerical stability
- assumptions, limitations and common misconceptions
- comparisons and alternatives
- applications and research connections
- exercises with solutions
- summary, glossary, revision sheet and mastery checklist

## Research orientation

Relevant topics should connect to experimental design, evaluation, model behaviour, LLM representations, safety research, robustness, dataset construction, annotation, calibration, uncertainty, causal reasoning and defensible scientific claims.

## Quality rules

- Never use unexplained technical jargon.
- Never substitute analogy for formal understanding.
- Never skip an essential mathematical step without marking it as omitted and explaining why.
- Never present code without connecting it to the algorithm.
- Keep notation and terminology consistent across modules.
- Verify important implementations against trusted references.
- Include tests, reproducibility controls and edge cases where appropriate.
- Separate mathematical facts, intuition, empirical observations and assumptions.
- Account for every topic in the syllabus.

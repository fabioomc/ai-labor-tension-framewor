# Analysis & Visualization Exploration Workflow

This document explains how exploratory investigation should be handled in Layer 4.

The goal is to preserve important intermediate work without mixing it indiscriminately with the official analytical layer.

---

# 1. Why Exploration Needs Its Own Layer

Layer 4 generates many possible analytical questions.

Some SQL work is:

- official
- stable
- portfolio-facing

Other SQL work is:

- diagnostic
- hypothesis-driven
- temporary
- focused on understanding unexpected results

These two types should not be mixed.

---

# 2. SQL Layers

## Official SQL Layer

Stable artifacts belong in:

- `sql/01_base/`
- `sql/02_views/`

These should represent:

- reusable architecture
- stable semantic access to the Layer 4 structure
- portfolio-facing analytical infrastructure

## Exploration Layer

Intermediate investigations should happen primarily in:

- `notebooks/05_analysis_visualization/01_framework_analysis_visualization.ipynb`

These are used when:

- a regime is too large or too small
- a category behaves unexpectedly
- an edge case needs diagnosis
- a possible refinement is being evaluated

Examples:

- investigating cross-map quadrant combinations or boundary cases
- inspecting `human_advantage_augmentation`
- comparing `augmentation_expansion` against `augmentation_reorganization`
- testing combinations between `regime_quadrant` and `temporal_map_quadrant`

---

# 3. What Should Be Documented

Exploratory work should be documented when it changes interpretation or future design.

Minimal documentation can be:

- a short notebook section
- a short markdown note when a design decision becomes stable
- a decision reflected later in Layer 4 documentation

Not every temporary query needs permanent documentation.

However, if an exploratory query:

- supports an important insight
- reveals a structural issue
- motivates a regime redesign
- becomes repeatedly useful

then it should be formalized in the notebook or promoted into final documentation.

---

# 4. Promotion Criteria

An exploratory analysis should be promoted when it becomes:

- conceptually stable
- repeatedly useful
- relevant to the portfolio narrative
- needed for reproducible reporting

Promotion paths:

- to a stable notebook section if it becomes part of the main analytical flow
- to `docs/analysis_visualization/` or `docs/semantic_integration/` if it changes the interpretation or documented logic of the framework

---

# 5. Recommended Practice

For each important exploratory investigation:

1. inspect the relevant SQL views in DBeaver or load them in the notebook
2. inspect whether the pattern is real and interpretable
3. decide whether it is:
   - temporary
   - useful but exploratory
   - stable enough to formalize
4. document or export only if it materially improves the framework

This keeps the project both rigorous and clean.

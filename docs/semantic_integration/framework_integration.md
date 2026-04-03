# Layer 4 Semantic Integration

This document defines the operational logic for **Layer 4 - Semantic Integration**.

Layer 4 is designed as an **integration + semantic structuring** layer. Its role is to consolidate module outputs into a coherent framework-level data model that supports downstream analysis and visualization.

Layer 4 should:

- integrate the module outputs into a unified occupational base
- define the main analytical maps of the framework
- connect task structure, temporal dynamics, labor market adjustment, and systemic importance
- expose a stable semantic layer for notebook-led analysis

Layer 4 should **not**:

- refactor the base modules
- rewrite the core index formulas in SQL
- alter the methodological decisions already consolidated in the module notes

---

# 1. Integration Principle

The framework operates primarily at the `soc_code_base` level.

The integration anchor remains:

- `data/processed/occupation_master.csv`

All module outputs should be left-joined onto this occupational universe.

Operational output:

- `data/processed/framework_occupational_base.csv`
- `data/processed/ai_labor_map_dataset.csv`
- `data/processed/temporal_pressure_map_dataset.csv`
- `data/processed/integrated_pressure_map_dataset.csv`

Build step:

- `scripts/build_layer_4_datasets.py`

This script is the documented Python integration step for Layer 4. It:

- loads `occupation_master.csv`
- merges the module outputs from `data/interim/features/`
- creates Layer 4 bands, primary-map quadrants, secondary synthesis fields, and narrative flags
- writes the processed Layer 4 datasets used by notebooks and SQL

This preserves:

- the full occupational base
- transparent structural missingness
- compatibility with notebook-driven analysis in Layer 5
- a clean bridge to SQL and visualization

---

# 2. Core Analytical Questions

Layer 4 is organized around four families of strategic questions.

## Task Structure

Question:

- how does AI relate to the internal structure of occupational work?

Core variables:

- `exposure`
- `ai_integration_potential`

## Temporal Materialization

Question:

- how quickly can the technological potential of AI materialize in practice?

Core variables:

- `institutional_friction`

## Labor Market Adjustment

Question:

- how does the labor market absorb, amplify, or resist the transformation?

Core variables:

- `market_pressure`
- `entry_barrier`

## Systemic Importance

Question:

- where does the transformation matter most in economic scale?

Core variables:

- `economic_stakes`

---

# 3. Primary Maps of Layer 4

## AI Labor Map

Question:

- how is AI distributed between substitution and complementarity in occupational work?

Axes:

- X-axis: `exposure`
- Y-axis: `ai_integration_potential`

This is the **primary task-core map** of the framework.

## Temporal Pressure Map

Question:

- where can AI materialize quickly and where is implementation constrained?

Axes:

- X-axis: `exposure`
- Y-axis: `institutional_friction`

This is the **primary temporal companion map**.

The `task_displacement_pressure x temporal_pressure` space is retained only as a **secondary technical analysis**, not as a third map in the interpretive core.

---

# 4. Structural Interpretation Layer

These components are official Layer 4 outputs, but they do not all occupy the same interpretive level.

## Quadrants

Used for rapid interpretation of the two primary maps.

### AI Labor Map quadrants

- `displacement_risk`
- `augmented_occupations`
- `stable_occupations`
- `human_advantage_occupations`

### Temporal Pressure Map quadrants

- `fast_disruption`
- `constrained_disruption`
- `low_relevance`
- `protected_stability`

## Regions

Each primary map also includes a 3 x 3 region structure based on tercile bands.

## Additional Interpretive Layers

The main contextual variables over the two primary maps are:

- `market_pressure`
- `entry_barrier`
- `economic_stakes`

These variables do not redefine quadrants. They qualify each occupation's position inside a map with:

- labor demand context
- supply-side rigidity
- systemic magnitude

## Secondary Synthesis

`task_displacement_pressure` and `temporal_pressure` remain official derived indices.

Their role is:

- summary
- ranking
- filtering
- synthesis support

## Secondary Technical Analysis

The `task_displacement_pressure x temporal_pressure` space is retained as a technical secondary analysis.

It may support:

- intensity + urgency checks
- internal ranking
- secondary charts

But it is not part of the main public-facing interpretive core.

The formal rule logic, precedence order, and interpretive definitions of the Layer 4 maps and fields are documented in:

- `docs/semantic_integration/regime_logic.md`
- `docs/semantic_integration/methodological_notes.md`

## Macro Occupational Groups

`macro_occupational_group` is an official Layer 4 variable.

Its function is to provide an intermediate analytical scale between:

- individual occupations
- whole-framework summaries

Recommended uses:

- facets
- comparative summaries
- rankings within group
- structural comparison across occupational families

---

# 5. Narrative Interpretation Layer

## Representative Occupations

Representative occupations are not indices. They are narrative anchors.

Their function is to:

- exemplify quadrants and regimes
- make visualizations more interpretable
- support portfolio communication

Representative occupations should be used for:

- selective labels in plots
- top examples by quadrant
- regime narrative tables

## Visual Interpretation Framework

Visual outputs are part of the analytical design of Layer 4 rather than a separate cosmetic step.

Each major figure should answer a clear analytical question, not merely display points.

---

# 6. Role of Each Index

- `exposure`
  - where can AI substitute work?

- `ai_integration_potential`
  - where can AI complement work?

- `task_displacement_pressure`
  - where does substitution tend to dominate complementarity?

- `institutional_friction`
  - where does AI implementation face practical barriers?

- `temporal_pressure`
  - where can AI-driven transformation happen more quickly?

- `market_pressure`
  - where is labor demand still strong?

- `entry_barrier`
  - where does labor supply adjust slowly?

- `economic_stakes`
  - where does transformation matter most in economic scale?

Required distinction:

- `institutional_friction` = barrier for AI to enter
- `entry_barrier` = barrier for labor to adjust

---

# 7. Layer 4 Analytical Outputs

## Tier 1 - Highest-impact visuals

- `AI Labor Map`
- `Temporal Pressure Map`

These visuals should anchor the communication of the project.

## Tier 2 - Support visuals

- `task_displacement_pressure x temporal_pressure` as secondary technical analysis
- `task_displacement_pressure × market_pressure`
- `task_displacement_pressure × entry_barrier`
- `temporal_pressure × market_pressure`
- `temporal_pressure × entry_barrier`

These figures deepen the narrative after the core maps.

## Tier 3 - Summaries and storytelling

- quadrant counts
- cross-map quadrant combination counts
- high-stakes ranking tables
- facets by `macro_occupational_group`
- labels based on representative occupations or extreme cases

---

# 8. Visualization-ready Datasets

Layer 4 produces dedicated outputs for the main analytical maps.

Core outputs:

- `data/processed/framework_occupational_base.csv`
- `data/processed/ai_labor_map_dataset.csv`
- `data/processed/temporal_pressure_map_dataset.csv`
- `data/processed/integrated_pressure_map_dataset.csv`

Recommended visual encodings:

- point size
  - `economic_stakes`

- point color
  - `task_displacement_pressure`
  - `temporal_pressure`
  - `market_pressure`
  - `entry_barrier`

- labels
  - representative occupations
  - high-stakes occupations
  - extreme cases

---

# 9. SQL Layer for Portfolio

SQL is implemented as a **semantic backbone** for Layer 4.

Its purpose is to show:

- integration discipline
- analytical segmentation
- clean relational organization
- stable map-oriented access layers
- support for notebook analysis

The SQL layer is organized as:

```text
sql/
  01_base/
  02_views/
```

## 01_base

Foundational views for:

- the integrated occupational base
- the core index selection
- segments, flags, and labels

## 02_views

Thematic analytical views for:

- task-core regime map
- temporal map
- integrated pressure space
- labor market adjustment
- systemic priority

The SQL layer is complementary, not primary. The main analytical narrative belongs in Layer 5.

---

# 10. Relationship to Layer 5

Layer 4 feeds the analysis notebook in:

- `notebooks/05_analysis_visualization/01_framework_analysis_visualization.ipynb`

Layer 5 should interpret the outputs of Layer 4 in this order:

1. AI Labor Map
2. Temporal Pressure Map
3. heterogeneity and contextual overlays
4. macro groups and representative occupations
5. cross-map and secondary diagnostics when useful
6. findings assembly

---

# 11. Current Operational Status

The repository is ready for Layer 4 because:

- the module outputs already exist
- the occupational master is stable
- methodological decisions are documented
- processed integration outputs can now feed both notebooks and SQL
- a portfolio-facing SQL layer can be built without rewriting the underlying framework logic

The work of Layer 4 is therefore:

integrate, segment, compare, visualize, and interpret.

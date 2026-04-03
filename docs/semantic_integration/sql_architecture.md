# Layer 4 SQL Architecture

This document explains the internal structure of the Layer 4 SQL layer.

It clarifies:

- why the SQL layer exists
- how the SQLite database is built
- the difference between the base table, base views, and thematic views
- the function of each main SQL artifact

This document should be read together with:

- `docs/semantic_integration/framework_integration.md`
- `docs/semantic_integration/methodological_notes.md`
- `docs/semantic_integration/regime_logic.md`
- `sql/README.md`

---

# 1. SQL Layer Purpose

The SQL layer is not where the framework indices are originally constructed.

Those are built upstream in notebooks and integrated in Python through:

- `scripts/build_layer_4_datasets.py`

The SQL layer begins after the Layer 4 processed datasets already exist.

Its purpose is to provide:

- relational organization
- clean analytical views
- stable semantic access for notebook-led analysis

---

# 2. Build Order

The SQL layer depends on the following sequence:

1. module outputs exist in `data/interim/features/`
2. `scripts/build_layer_4_datasets.py` creates the processed Layer 4 CSVs
3. `scripts/build_sqlite_db.py` loads `framework_occupational_base.csv` into SQLite
4. the SQL scripts in `sql/01_base/` and `sql/02_views/` are applied

This means the SQL layer is a downstream analytical layer, not the main framework pipeline.

---

# 3. Table vs View

## Base Table

The physical table in SQLite is:

- `framework_occupational_base`

This table is the relational version of:

- `data/processed/framework_occupational_base.csv`

It stores the integrated Layer 4 dataset.

It already contains:

- core indices
- bands
- quadrants
- regions
- narrative flags

## Base Views

The base views in `sql/01_base/` reorganize the integrated table into reusable analytical access layers.

They do not create new framework logic.

They exist to:

- standardize SQL access
- keep downstream queries cleaner
- separate broad access from narrower analytical use cases

## Thematic Views

The thematic views in `sql/02_views/` organize the SQL layer by major analytical question.

They create subject-specific access layers for:

- task-core interpretation
- temporal interpretation
- labor market adjustment
- systemic priority
- secondary technical synthesis

---

# 4. Base Views

## `vw_framework_occupational_base`

Source:

- `sql/01_base/01_vw_framework_occupational_base.sql`

Function:

- broad official SQL access layer for the integrated Layer 4 base

Why it exists:

- to avoid making all downstream SQL depend directly on the physical table
- to stabilize the official analytical surface of the Layer 4 base

## `vw_framework_core_indices`

Source:

- `sql/01_base/02_vw_framework_core_indices.sql`

Function:

- compact analytical view over the core indices

Why it exists:

- to support cleaner queries focused on the framework core without all segment labels and flags

## `vw_framework_segments`

Source:

- `sql/01_base/03_vw_framework_segments.sql`

Function:

- compact analytical view over interpretive segments

Why it exists:

- to separate classification logic from continuous score logic

---

# 5. Thematic Views

## `vw_ai_labor_map`

Function:

- task-core analytical view for the primary AI Labor Map

## `vw_temporal_pressure_map`

Function:

- temporal analytical view centered on `exposure × institutional_friction`

## `vw_integrated_pressure_technical`

Function:

- secondary technical view centered on `task_displacement_pressure × temporal_pressure`

## `vw_labor_market_adjustment`

Function:

- analytical view for labor market adjustment questions

## `vw_systemic_priority`

Function:

- analytical view for prioritization and systemic importance

---

# 6. Why This Layer Matters

The SQL architecture makes the Layer 4 outputs:

- more reproducible
- easier to explore
- easier to explain
- easier to inspect before notebook analysis

It also strengthens the project professionally by showing a clear separation between:

- framework construction
- relational analytical infrastructure
- notebook-led analytical interpretation

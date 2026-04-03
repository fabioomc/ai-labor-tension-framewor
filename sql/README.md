# Layer 4 SQL Semantic Layer

This folder contains the **official SQL backbone** for Layer 4.

In the project structure:

- `scripts/` build the processed datasets
- `sql/` defines the stable semantic layer used by the framework
- `notebooks/05_analysis_visualization/01_framework_analysis_visualization.ipynb` is the main analysis surface
- `docs/` keep methodology and final conclusions

The SQL layer is intentionally narrow. Its job is to provide:

- a clean integrated occupational base
- stable analytical views for the two primary maps
- support views for contextual and secondary reading

It is **not** the main place for quadrant-by-quadrant interpretation or exploratory findings.

## Folder Structure

```text
sql/
  README.md
  01_base/
  02_views/
```

## Backbone Views

Base layer:

- `01_base/01_vw_framework_occupational_base.sql`
- `01_base/02_vw_framework_core_indices.sql`
- `01_base/03_vw_framework_segments.sql`

Primary map views:

- `02_views/01_vw_ai_labor_map.sql`
- `02_views/02_vw_temporal_pressure_map.sql`

Support views:

- `02_views/03_vw_integrated_pressure_technical.sql`
- `02_views/04_vw_labor_market_adjustment.sql`
- `02_views/05_vw_systemic_priority.sql`

These views are the main SQL showcase of the project. They express the layered analytical design of Layer 4 and serve as the source for notebook analysis.

## Required Table and Database

All SQL files assume a loaded table named:

- `framework_occupational_base`

This table mirrors:

- `data/processed/framework_occupational_base.csv`

The repository can materialize the SQL layer into:

- `data/processed/framework_analysis.db`

Build order:

1. run `scripts/build_layer_4_datasets.py`
2. run `scripts/build_sqlite_db.py`

The SQLite build applies:

- all views in `01_base`
- all views in `02_views`

## Intended Reading Order

1. inspect `01_base`
2. inspect `02_views`
3. move to the Layer 4 notebook for the main analytical narrative

## Notes on Exports

`data/processed/sql_exports/` is a local working folder only.

CSV exports may be produced during analysis, but they are not part of the core portfolio narrative. Final evidence should live in notebook outputs and curated figures/tables.

# DBeaver Workflow

This project uses SQLite as the execution target for the Layer 4 semantic SQL layer.

## Database File

Open this file in DBeaver:

- `data/processed/framework_analysis.db`

## What You Should See

Main table:

- `framework_occupational_base`

Views:

- `vw_framework_occupational_base`
- `vw_framework_core_indices`
- `vw_framework_segments`
- `vw_ai_labor_map`
- `vw_temporal_pressure_map`
- `vw_integrated_pressure_technical`
- `vw_labor_market_adjustment`
- `vw_systemic_priority`

## Recommended DBeaver Flow

1. Open the SQLite database.
2. Inspect the base table columns and row count.
3. Open the views to confirm the thematic analytical layer.
4. Use the views as the semantic backbone for notebook analysis.
5. Export query outputs only when a temporary CSV is useful for a specific notebook check.

## High-value First Views

Start with:

- `vw_framework_occupational_base`
- `vw_ai_labor_map`
- `vw_temporal_pressure_map`
- `vw_labor_market_adjustment`
- `vw_systemic_priority`

## Export Suggestions

Good export candidates:

- temporary notebook tables
- filtered occupation slices
- ad hoc narrative tables when a CSV is useful

## Rebuild

If the processed CSV changes, rebuild the SQLite database with:

```powershell
python scripts/build_sqlite_db.py
```

# 04 Semantic Integration

This directory corresponds to **Layer 4 - Semantic Integration**.

Unlike the earlier notebook layers, Layer 4 is not primarily notebook-driven.

Its main artifacts live in:

- `scripts/build_layer_4_datasets.py`
- `scripts/build_sqlite_db.py`
- `data/processed/`
- `sql/01_base/`
- `sql/02_views/`

This layer is responsible for:

- integrating module outputs into the framework occupational base
- generating Layer 4 processed datasets
- materializing the semantic SQLite layer

Interpretive analysis begins in:

- `notebooks/05_analysis_visualization/`

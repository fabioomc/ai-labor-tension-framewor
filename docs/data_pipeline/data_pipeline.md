# Data Pipeline

This document describes the operational data pipeline of the **AI Labor Tension Framework**, including data sources, cleaning stages, integration keys, and feature outputs.

The goal is to make the project easier to understand, reproduce, and maintain as the framework evolves.

---

## Pipeline Objective

The data pipeline prepares occupational datasets used to construct the framework modules.

It performs four main functions:

1. load raw datasets from external sources
2. clean and standardize occupation-level inputs
3. construct module-level feature datasets
4. organize outputs for downstream analysis and framework integration

---

## Pipeline Structure

The project currently follows a notebook-driven pipeline organized into four data stages:

`data/raw -> data/interim/cleaned -> data/interim/features -> data/processed`

### data/raw

Contains source files exactly as downloaded or extracted from external datasets.

Main sources:

- `data/raw/onet/`
- `data/raw/bls_employment_projections/`
- `data/raw/bls_oews/`
- `data/raw/licensing/`
- `data/raw/crosswalk/`

These files are treated as immutable inputs.

---

### data/interim/cleaned

Contains cleaned and standardized source-level datasets.

These files preserve source structure where useful, but harmonize identifiers, variable names, and selected fields.

Current cleaned outputs include:

- `onet_work_activities_im.csv`
- `onet_skills_im.csv`
- `onet_abilities_im.csv`
- `onet_job_zones.csv`
- `onet_education_experience_training.csv`
- `onet_work_context.csv`
- `bls_employment_projections_cleaned.csv`
- `bls_oews_cleaned.csv`
- `licensing_cleaned.csv`

---

### data/interim/features

Contains module-level feature datasets constructed from the cleaned data.

These files are the direct inputs used in downstream module analysis and framework integration.

Current feature outputs include:

- `exposure_features.csv`
- `exposure_features_full.csv`
- `ai_integration_potential_features.csv`
- `ai_integration_potential_features_full.csv`
- `market_pressure_features.csv`
- `entry_barrier_features.csv`
- `entry_barrier_features_full.csv`
- `economic_stakes_features.csv`
- `task_displacement_pressure_features.csv`
- `temporal_pressure_features.csv`

In the current project stage, some modules export both:

- a minimal pipeline-facing dataset
- a fuller analytical dataset for inspection and validation

This convention is partially implemented and may be standardized further later.

---

### data/processed

Contains integrated or master datasets used across the framework.

Current processed outputs include:

- `occupation_master.csv`

At the current stage of the project, `data/processed` is still relatively lightweight. Most module-specific outputs are stored in `data/interim/features`.

---

## Primary Data Sources

### O*NET

Used for:

- Work Activities
- Work Context
- Education, Training, and Experience
- Job Zones
- supporting reference tables

Main role in the framework:

- `Exposure`
- `AI Integration Potential`
- `Institutional Friction`
- part of `Entry Barrier`

---

### BLS Employment Projections

Used for:

- employment growth
- annual occupational openings
- current and projected employment
- reference wage field included in source table

Main role in the framework:

- `Market Pressure`

---

### BLS OEWS

Used for:

- employment size
- median wage

Main role in the framework:

- `Economic Stakes`

---

### CPS Licensing Data

Used for:

- licensing/certification prevalence by occupation

Main role in the framework:

- institutional component of `Entry Barrier`

---

### OCC2010 to SOC Crosswalk

Used for:

- mapping CPS occupational codes to the SOC-based framework structure

Main role in the framework:

- alignment of licensing data with all other framework datasets

---

## Occupational Keys

The pipeline uses multiple occupation identifiers depending on source and stage.

### soc_code

Represents the full occupation code as provided by a source dataset.

Examples:

- O*NET-SOC codes with decimal detail
- BLS SOC codes

This field is useful when source-level detail must be preserved.

---

### soc_code_base

Represents the base SOC code without decimal specialization.

This is the main integration key used across the framework.

It is derived by truncating the decimal suffix from full occupation codes.

Example:

- `11-1011.00` -> `11-1011`

The framework currently operates primarily at the `soc_code_base` level.

---
## Operational Naming Convention

The project distinguishes between:

- conceptual names used in documentation
- operational names used in datasets and notebook outputs

Conceptual names remain in Title Case, for example:

- Exposure
- AI Integration Potential
- Entry Barrier
- Temporal Pressure

Operational dataset columns use `snake_case`.

Current baseline index columns are:

- `exposure`
- `ai_integration_potential`
- `market_pressure`
- `entry_barrier`
- `economic_stakes`
- `task_displacement_pressure`
- `temporal_pressure`

Internal components may also appear in outputs when analytically useful, for example:

- `exposure_base`
- `physical_intensity`
- `human_intensity`
- `institutional_friction`

This convention should be preserved in future outputs and framework-level integration tables.

---


### OCC2010

Represents Census occupation codes used in the CPS licensing data.

These codes are used only as an intermediate key before crosswalking to `soc_code` and `soc_code_base`.

---

## Master Occupation Table

The processed master table is:

- `data/processed/occupation_master.csv`

It defines the occupation universe used across the project and provides a common title mapping.

Current structure:

- `soc_code_base`
- `occupation_title`

Current construction rule:

- occupations are first read from O*NET Occupation Data
- `soc_code_base` is derived from the full O*NET-SOC code
- one record is retained per base SOC code

This table functions as the primary occupation reference for merges and labeling.

---

## Notebook Structure

The pipeline is currently implemented through notebooks.

### 01_data_pipeline

Located in `notebooks/01_data_pipeline/`

Responsible for source inspection, cleaning, and standardized source-level outputs.

Current notebooks:

- `01_onet_data_preparation.ipynb`
- `02_labor_market_data_preparation.ipynb`
- `03_licensing_data_preparation.ipynb`

---

### 02_modules

Located in `notebooks/02_modules/`

Responsible for feature engineering of framework modules.

Current notebooks:

- `01_exposure_feature_engineering.ipynb`
- `02_ai_integration_potential_feature_engineering.ipynb`
- `03_market_pressure_engineering.ipynb`
- `04_entry_barrier_engineering.ipynb`
- `05_economic_stakes_engineering.ipynb`
- `06_task_displacement_pressure.ipynb`
- `07_temporal_pressure.ipynb`

---

### 03_analysis

Located in `notebooks/03_analysis/`

Responsible for empirical validation, robustness checks, and analytical inspection of module outputs.

Current notebooks:

- `exposure/exposure_analysis.ipynb`
- `ai_integration_potential/ai_integration_potential_analysis.ipynb`
- `labor_market/labor_market_analysis.ipynb`

---

## Source-to-Module Mapping

### Exposure

Input:

- `onet_work_activities_im.csv`

Output:

- `exposure_features.csv`
- `exposure_features_full.csv`

---

### AI Integration Potential

Input:

- `onet_work_activities_im.csv`

Output:

- `ai_integration_potential_features.csv`
- `ai_integration_potential_features_full.csv`

---

### Market Pressure

Input:

- `bls_employment_projections_cleaned.csv`

Output:

- `market_pressure_features.csv`

---

### Entry Barrier

Input:

- `onet_education_experience_training.csv`
- `licensing_cleaned.csv`

Output:

- `entry_barrier_features.csv`
- `entry_barrier_features_full.csv`

Note:

- `onet_job_zones.csv` is currently retained as an auxiliary cleaned dataset, but is not part of the baseline Entry Barrier specification.

---

### Economic Stakes

Input:

- `bls_oews_cleaned.csv`

Output:

- `economic_stakes_features.csv`

---

### Institutional Friction

Input:

- `onet_work_context.csv`

Output:


Note:

- Institutional Friction functions primarily as an internal component of `Temporal Pressure`.

---

### Task Displacement Pressure

Input:

- `exposure_features.csv`
- `ai_integration_potential_features.csv`

Output:

- `task_displacement_pressure_features.csv`

---

### Temporal Pressure

Input:

- `exposure_features.csv`
- `onet_work_context.csv`

Output:

- `temporal_pressure_features.csv`

---

## Operational Notes

### Wage sources

The project currently contains wage fields in more than one cleaned source:

- `bls_employment_projections_cleaned.csv`
- `bls_oews_cleaned.csv`

At the current stage, the baseline module usage is:

- `Market Pressure` uses Employment Projections
- `Economic Stakes` uses OEWS

This distinction should be preserved in downstream integration unless explicitly revised.

---

### Licensing assumptions

The CPS licensing data is aggregated to occupation level using survey weights and then crosswalked from `OCC2010` to SOC.

In the baseline implementation:

- missing licensing values are operationally treated as absence of institutional restriction in the Entry Barrier module

This is a modeling assumption and should be interpreted accordingly.

---

### Coverage differences

Not all modules cover exactly the same set of occupations.

Coverage depends on source availability and module construction rules.

This is especially relevant for:

- O*NET-based modules
- licensing-based measures
- derived metrics that depend on overlap between modules

Framework-level integration should therefore make explicit which occupational universe is being analyzed in each case.

---

## Current Pipeline Status

The pipeline is currently **not yet migrated to a script-based `src` architecture**.

At this stage, the project is intentionally notebook-driven.

This means:

- notebooks are the primary implementation layer
- cleaned data and features are already materialized in `data/`
- documentation and methodological notes are used to stabilize definitions before later code modularization

This is appropriate for the current research and framework-development stage of the project.

---

# AI Labor Tension Framework
## Project Architecture

This document describes the **technical architecture of the AI Labor Tension Framework project**, including the current notebook-driven pipeline, implementation layers, data organization, and the relationship between module construction, analysis, and downstream framework integration.

The goal of this document is to provide a **clear operational map of the project** while preserving flexibility for future expansion.

---

# 1. Documentation Layers

The project currently separates documentation into four complementary layers.

## 1. Conceptual Overview

Explains the motivation and theoretical foundations of the framework.

Location:

`docs/framework_overview.md`

---

## 2. Conceptual Structure

Describes the analytical layers and core modules of the framework.

Location:

`docs/framework_structure.md`

---

## 3. Implementation Architecture

Describes how the framework is implemented operationally in the repository.

Location:

`docs/architecture.md`

---

## 4. Operational and Methodological Support

Provides two forms of implementation support:

- pipeline documentation
- methodological development notes by module

Locations:

- `docs/data_pipeline/data_pipeline.md`
- `docs/modules/`
- `docs/modules/methodological_notes/`
- `docs/semantic_integration/`
- `docs/analysis_visualization/`

Together, these documents connect the conceptual framework to the actual data pipeline and module implementation.

---

# 2. Current Implementation Model

The current project is **notebook-driven**.

This means that, at the present stage:

- data preparation is implemented primarily in notebooks
- module construction is implemented primarily in notebooks
- empirical validation is implemented primarily in notebooks
- `src/` is reserved for future modularization rather than current baseline execution

This is an intentional choice.

The project is still in an active framework-development stage, where conceptual refinement, methodological testing, and analytical validation are more important than early code abstraction.

---

# 3. Project Directory Structure

The repository currently follows this high-level structure:

```text
ai-labor-tension-framework/
  data/
    raw/
    interim/
      cleaned/
      features/
    processed/
  notebooks/
    01_data_pipeline/
    02_modules/
    03_analysis/
    04_semantic_integration/
    05_analysis_visualization/
  src/
    modules/
  docs/
    framework_overview.md
    framework_structure.md
    architecture.md
    data_pipeline/
      data_pipeline.md
    semantic_integration/
      README.md
      framework_integration.md
      methodological_notes.md
      regime_logic.md
      sql_architecture.md
    analysis_visualization/
      README.md
      analysis_design.md
      exploration_workflow.md
    modules/
      methodological_notes/
  outputs/
  README.md
```

This structure separates:

- source data and transformed data
- pipeline notebooks, module notebooks, and analysis notebooks
- conceptual documentation and methodological support
- current implementation from future code modularization

---

# 4. Data Architecture

The current data architecture follows four stages:

`data/raw -> data/interim/cleaned -> data/interim/features -> data/processed`

## data/raw

Contains original source datasets exactly as downloaded or extracted.

Main source groups include:

- O*NET
- BLS Employment Projections
- BLS OEWS
- CPS licensing data
- occupational crosswalk files

These files are treated as immutable inputs.

---

## data/interim/cleaned

Contains source-level cleaned datasets.

These outputs standardize:

- identifiers
- selected variables
- variable names
- source-specific filters

Examples include:

- `onet_work_activities_im.csv`
- `onet_work_context.csv`
- `onet_education_experience_training.csv`
- `bls_employment_projections_cleaned.csv`
- `bls_oews_cleaned.csv`
- `licensing_cleaned.csv`

---

## data/interim/features

Contains module-level outputs constructed from cleaned data.

These are the main intermediate outputs used by:

- derived metrics
- module analysis notebooks
- future framework integration

Current outputs include:

- module feature datasets
- derived metric datasets
- selected internal component outputs when analytically necessary

Examples include:

- `exposure_features.csv`
- `ai_integration_potential_features.csv`
- `market_pressure_features.csv`
- `entry_barrier_features.csv`
- `economic_stakes_features.csv`
- `task_displacement_pressure_features.csv`
- `temporal_pressure_features.csv`

---

## data/processed

Contains master or integrated framework-level datasets.

At the current stage, this layer remains relatively lightweight.

The main processed file currently used across the project is:

- `occupation_master.csv`

Future framework-level integration is expected to expand this layer.

Current Layer 4 outputs include:

- `framework_occupational_base.csv`
- `ai_labor_map_dataset.csv`
- `temporal_pressure_map_dataset.csv`
- `integrated_pressure_map_dataset.csv`

---

# 5. Occupational Keys and Integration Logic

The project uses multiple occupational identifiers depending on data source and pipeline stage.

## soc_code

Represents the full source occupation code.

This is useful when preserving source-level detail.

---

## soc_code_base

Represents the base SOC code without decimal specialization.

This is the **main integration key of the framework**.

The current framework operates primarily at the `soc_code_base` level.

---
## Operational Naming Convention

The architecture distinguishes between:

- conceptual module names used in documentation
- operational variable names used in datasets and notebook outputs

Conceptual names remain in Title Case.

Operational names use `snake_case`.

Current baseline index variables are:

- `exposure`
- `ai_integration_potential`
- `market_pressure`
- `entry_barrier`
- `economic_stakes`
- `task_displacement_pressure`
- `temporal_pressure`

Internal analytical components may also appear in outputs, such as:

- `exposure_base`
- `physical_intensity`
- `human_intensity`
- `institutional_friction`
- `exposure_adj`
- `ai_integration_adj`
- `friction_adj`

This convention allows conceptual clarity in documentation while preserving clean, portable column names for analysis and future SQL integration.

---


## OCC2010

Represents Census occupation codes used in CPS licensing data.

This identifier is used only as an intermediate key prior to crosswalking into the SOC-based framework structure.

---

## occupation_master

The processed master occupation table provides the occupation universe used across the project.

Current columns:

- `soc_code_base`
- `occupation_title`

This table serves as the main labeling and merge reference across notebooks and module outputs.

---

# 6. Notebook Architecture

The current implementation is organized into five notebook layers.

## 01_data_pipeline

Located in:

`notebooks/01_data_pipeline/`

Purpose:

- inspect raw data sources
- clean and standardize source-level inputs
- generate cleaned datasets used by the module layer

Current notebooks:

- `01_onet_data_preparation.ipynb`
- `02_labor_market_data_preparation.ipynb`
- `03_licensing_data_preparation.ipynb`

---

## 02_modules

Located in:

`notebooks/02_modules/`

Purpose:

- construct module-level indices
- generate feature outputs
- produce baseline datasets for downstream analysis and integration

Current notebooks:

- `01_exposure_feature_engineering.ipynb`
- `02_ai_integration_potential_feature_engineering.ipynb`
- `03_market_pressure_engineering.ipynb`
- `04_entry_barrier_engineering.ipynb`
- `05_economic_stakes_engineering.ipynb`
- `06_task_displacement_pressure.ipynb`
- `07_temporal_pressure.ipynb`

---

## 03_analysis

Located in:

`notebooks/03_analysis/`

Purpose:

- validate module behavior
- run robustness and sensitivity checks
- inspect distributions, component structure, and occupational rankings

Current notebooks:

- `exposure/exposure_analysis.ipynb`
- `ai_integration_potential/ai_integration_potential_analysis.ipynb`
- `labor_market/labor_market_analysis.ipynb`

This layer provides empirical support for the methodological decisions recorded in `docs/modules/methodological_notes/`.

---

## 04_semantic_integration

Located in:

`notebooks/04_semantic_integration/`

Purpose:

- represent the semantic integration layer of the framework
- bridge scripts, processed datasets, and SQL views
- document that Layer 4 is infrastructure-led rather than notebook-led

This layer does not currently depend on a main working notebook.

Its operational logic lives primarily in:

- `scripts/build_layer_4_datasets.py`
- `scripts/build_sqlite_db.py`
- `sql/01_base/`
- `sql/02_views/`

---

## 05_analysis_visualization

Located in:

`notebooks/05_analysis_visualization/`

Purpose:

- analyze the two primary framework maps
- interpret contextual overlays and heterogeneity
- review macro groups and representative occupations
- assemble final findings and visualization logic

Current notebook:

- `01_framework_analysis_visualization.ipynb`

---

# 7. Output Conventions

Module outputs currently follow two practical conventions.

## 1. Baseline feature output

Format:

`*_features.csv`

Purpose:

- pipeline-facing output
- module integration
- derived metric construction
- future framework-level joins

This is the primary operational output of a module.

---

## 2. Extended analytical output

Format:

`*_features_full.csv`

Purpose:

- detailed inspection
- decomposition of module components
- module analysis notebooks
- robustness and validation support

This output exists only when needed.

It is intentionally optional rather than mandatory for every module.

---

## Current interpretation

The project therefore distinguishes between:

- **operational outputs** for pipeline use
- **analytical outputs** for module validation

This convention is already meaningful and will be maintained unless future standardization suggests otherwise.

---

# 8. Computational Layers of the Framework

The framework is currently organized into five computational layers.

## Layer 1 - Data Pipeline

Responsible for:

- loading source data
- cleaning source-level datasets
- harmonizing identifiers
- producing cleaned inputs for module construction

Main outputs:

- cleaned source files in `data/interim/cleaned`
- `occupation_master.csv`

---

## Layer 2 - Base Modules

Responsible for constructing the core dimensions of the framework.

Base modules include:

- Exposure
- AI Integration Potential
- Market Pressure
- Entry Barrier
- Economic Stakes

These modules are constructed directly from cleaned occupational inputs.

---

## Layer 3 - Derived Metrics

Responsible for combining base modules and internal components into higher-order analytical metrics.

Derived metrics include:

- Task Displacement Pressure
- Temporal Pressure

This layer also makes use of internal components such as Institutional Friction.

---

## Layer 4 - Semantic Integration

Responsible for:

- consolidating module outputs into an integrated framework-level dataset
- defining framework-level quadrants, regions, bands, and semantic fields
- materializing the SQLite and SQL semantic layer
- exposing stable analytical views for downstream analysis

This layer is infrastructure-oriented. It is where the framework becomes a stable analytical data model.

This is also the layer where the **SQL semantic layer** enters most strongly, especially for:

- joins
- analytical views
- intermediate tables
- notebook-facing semantic access

At this stage, SQL is treated as a **semantic backbone**, not as the main interpretive workspace.

---

## Layer 5 - Analysis & Visualization

Responsible for transforming semantic integration outputs into interpretable analysis, findings, and visual communication.

Main outputs include:

- AI Labor Map
- Temporal Pressure Map
- quadrant-by-quadrant interpretation
- heterogeneity checks
- macro-group and representative occupation analysis
- framework-level analytical figures and findings

This layer will be fed by outputs from Layer 4.

---

# 9. Module Dependency Structure

## Exposure

Built from:

- O*NET Work Activities
- conceptual task mapping
- physical constraint
- human constraint

---

## AI Integration Potential

Built from:

- O*NET Work Activities
- conceptual integration mapping
- physical constraint

---

## Market Pressure

Built from:

- BLS Employment Projections
- projected employment growth
- occupational openings rate

---

## Entry Barrier

Built from:

- O*NET education, experience, and training variables
- occupational licensing data

---

## Economic Stakes

Built from:

- BLS OEWS employment
- BLS OEWS median wage

---

## Task Displacement Pressure

Built from:

- Exposure
- AI Integration Potential
- controlled rescaling of both components
- conditional moderation parameter

Current baseline formulation:

`exposure_adj * (1 - alpha * ai_integration_adj * exposure_adj)`

---

## Temporal Pressure

Built from:

- Exposure
- Institutional Friction
- controlled rescaling of both components

Current baseline formulation:

`exposure_adj * (1 - friction_adj)`

Institutional Friction is treated as an internal component of Temporal Pressure rather than as a standalone framework module.

---

# 10. Relationship Between Modules, Notes, and Analysis

Each module is currently supported by three implementation layers:

1. `docs/modules/`
   provides the formal conceptual and methodological definition

2. `docs/modules/methodological_notes/`
   records the development path, discarded alternatives, and rationale for final specification

3. `notebooks/03_analysis/`
   provides empirical validation, sensitivity checks, and structural inspection

This three-part structure is one of the core strengths of the current project architecture.

It allows the framework to remain:

- conceptually explicit
- methodologically transparent
- empirically inspectable

---

# 11. Current Architectural Status

The current architecture should be understood as:

- conceptually mature
- methodologically documented
- operationally notebook-driven
- not yet fully modularized into `src`
- ready for integrated framework analysis

At this stage, the most important priority is not code refactoring, but preserving coherence between:

- module definitions
- methodological notes
- notebook outputs
- framework integration logic

---

# 12. Future Extensions

Planned future extensions include:

- further stabilization of semantic integration outputs
- richer framework-level analytical notebooks
- visualization datasets and dashboard outputs
- later migration of stable logic into `src` when the framework is sufficiently settled

---

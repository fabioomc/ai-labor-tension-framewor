# AI Labor Tension Framework

The **AI Labor Tension Framework** is a data-driven analytical framework designed to study how artificial intelligence technologies interact with occupations in the labor market.

Rather than focusing only on automation risk, the framework analyzes the **structural tension between technological capability, AI-human complementarity, labor market dynamics, institutional constraints, and economic impact**.

The objective is to provide a **multidimensional model of AI-driven labor market transformation**.

---

# Motivation

Most discussions about artificial intelligence and jobs focus on **automation risk**.

However, technological change rarely operates in isolation. The impact of AI on occupations depends on multiple interacting forces:

- the **technical feasibility** of performing tasks with AI
- the **capacity to integrate AI into human work**
- **labor market demand dynamics**
- **institutional constraints on implementation speed**
- the **economic importance of occupations**

The AI Labor Tension Framework integrates these dimensions to provide a more complete understanding of how AI may reshape the labor market.

---

# Framework Overview

The framework is organized into five computational layers.

## 1. Data Pipeline

- source cleaning
- occupational harmonization
- baseline processed inputs

## 2. Base Modules

- **Exposure**
- **AI Integration Potential**
- **Market Pressure**
- **Entry Barrier**
- **Economic Stakes**

## 3. Derived Metrics

- **Task Displacement Pressure**
- **Temporal Pressure**

## 4. Semantic Integration

- integrated framework occupational base
- quadrants, regions, bands, and flags
- SQLite and SQL semantic views

## 5. Analysis & Visualization

- map interpretation
- heterogeneity analysis
- macro-group and representative occupation analysis
- figures and findings

---

# Core Components

## Exposure

Measures the degree to which the **tasks of an occupation are technologically compatible with AI systems and can be realistically substituted in practice**.

Exposure captures the **substitution dimension** of AI impact.

The module is built from O*NET Work Activities using conceptually grouped AI-compatible task domains, including:

- routine cognitive intensity
- structured information processing
- pattern recognition and classification
- rule-based decision making
- knowledge-based interpretation

The final measure is adjusted for:

- physical execution constraints
- irreducible human task constraints

Conceptually:

`Exposure = cognitive AI compatibility x physical constraint adjustment x human constraint adjustment`

Exposure therefore represents the **realizable technological capability of AI to perform occupational tasks**.

---

## AI Integration Potential

Measures the extent to which the **non-substitutable human components of an occupation can be augmented by AI systems**.

AI Integration Potential captures the **complementarity dimension** of AI impact.

The module is built from O*NET Work Activities grouped into domains such as:

- relational and interpersonal integration
- coordination and organizational integration
- cognitive and strategic integration
- technical and creative integration

The final measure is adjusted for physical execution constraints, reflecting the fact that some occupations remain difficult to augment in practice even when cognitive or relational tasks are present.

AI Integration Potential therefore represents the **realizable capacity for AI-human complementarity**.

---

## Task Displacement Pressure

A derived metric capturing the extent to which **AI substitution pressure outweighs AI-human complementarity** within an occupation.

It is constructed from Exposure and AI Integration Potential using a moderated multiplicative formulation.

Conceptually:

- high Exposure increases displacement pressure
- high AI Integration Potential reduces displacement pressure, but does not eliminate it

This metric captures the balance between:

- substitution capability
- complementarity capability

Occupations with high Task Displacement Pressure are those where AI can perform a large share of task content and where the remaining human core is less amenable to productive AI integration.

---

## Market Pressure

Measures **labor demand dynamics** for occupations.

Variables include:

- projected employment growth
- occupational openings rate

Market Pressure captures **demand-side labor market signals** and indicates whether an occupation faces stronger or weaker hiring pressure.

---

## Entry Barrier

Measures **structural barriers that limit entry into occupations**, slowing labor supply adjustment.

Components include:

- education requirements
- related work experience
- on-the-job training
- occupational licensing or certification proxies

Entry Barrier captures **labor supply rigidity**.

---

## Temporal Pressure

Measures the **expected speed of AI adoption within an occupation**.

Temporal Pressure combines:

- **Exposure**, representing technological applicability
- **Institutional Friction**, representing practical implementation constraints related to error sensitivity, responsibility, and precision requirements

Conceptually:

- high Exposure increases adoption speed potential
- high Institutional Friction slows adoption speed

Temporal Pressure therefore captures how rapidly AI technologies may realistically be implemented in practice.

---

## Economic Stakes

Measures the **economic magnitude of occupations within the labor market**.

Variables include:

- employment size
- median wage

This dimension captures the **scale of potential economic disruption**.

---

# Main Visualization Logic

The interpretive core of the framework is built around two primary maps:

- **AI Labor Map**
  - X-axis: **Exposure**
  - Y-axis: **AI Integration Potential**

- **Temporal Pressure Map**
  - X-axis: **Exposure**
  - Y-axis: **Institutional Friction**

These maps are interpreted with contextual overlays such as:

- `market_pressure`
- `entry_barrier`
- `economic_stakes`

---

# Data Sources

The framework integrates multiple occupational datasets.

Primary sources include:

**O*NET Database**

- Work Activities
- Work Context
- Education
- Experience
- Training

**Bureau of Labor Statistics**

Employment Projections:

- projected employment growth
- occupational openings
- current employment

Occupational Employment and Wage Statistics (OEWS):

- employment size
- median wage

**Occupational Licensing Datasets**

Used to estimate institutional entry barriers.

All datasets are aligned using **SOC codes (Standard Occupational Classification)**.

---

# Project Architecture

The project follows a modular data science pipeline architecture.

`Data Pipeline -> Base Modules -> Derived Metrics -> Semantic Integration -> Analysis & Visualization`

---

# Repository Structure

```text
ai-labor-tension-framework/
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── notebooks/
├── src/
│   ├── data_pipeline/
│   ├── modules/
│   └── visualization/
├── docs/
│   ├── framework_overview.md
│   ├── framework_structure.md
│   ├── architecture.md
│   └── modules/
└── outputs/
    ├── tables/
    ├── figures/
    └── reports/
```

---

# Documentation

Detailed documentation is available in the `docs` directory.

Core documents:

- `docs/framework_overview.md`
- `docs/framework_structure.md`
- `docs/architecture.md`

Module documentation:

- `docs/modules/exposure.md`
- `docs/modules/ai_integration_potential.md`
- `docs/modules/task_displacement_pressure.md`
- `docs/modules/market_pressure.md`
- `docs/modules/entry_barrier.md`
- `docs/modules/temporal_pressure.md`
- `docs/modules/economic_stakes.md`

Framework integration and analysis documentation:

- `docs/semantic_integration/`
- `docs/analysis_visualization/`

---

# Project Status

- conceptual framework defined
- module documentation substantially updated
- pipeline implementation and notebook validation in progress

Current priorities include:

- aligning high-level documentation with module specifications
- validating notebook implementations against module definitions
- integrating module outputs into a unified semantic framework dataset
- building the main analysis and visualization layer

---

# Future Extensions

Possible future extensions include:

- interactive web applications for occupation-level analysis
- integration with job posting datasets
- regional labor market analysis
- dynamic monitoring of AI adoption

---

# Research Applications

The AI Labor Tension Framework can support:

- labor market research
- AI policy discussions
- economic impact analysis
- occupational transition studies
- public communication of technological change

---

# Author

Project developed by **Fabio Okazaki**.

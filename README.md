# Manuscript Figures – Code Repository

This repository contains Python scripts to generate Figures 1–3 for our manuscript. Each script is self-contained and uses open-source libraries for visualization.

## Figures Overview

### 📊 `fig1.py` – Model Accuracy Across Populations

Generates a two-panel figure:
- **Panel A**: Bar chart comparing accuracy of `DeepVariant` and `Fairness-Aware Octopus` across three population groups (European, African, Indigenous), with standard error bars.
- **Panel B**: Pie chart showing proportional representation of populations in the genomic datasets used for training.

### 🧠 `fig2.py` – AI-Driven Drug Discovery Pipeline

Visualizes the conceptual stages of an AI-driven drug development pipeline, including:
- Target Identification
- Generative AI Design
- In Silico Screening
- Molecular Dynamics
- Synthesis
- CRISPR Validation

Flow is represented with arrows and emojis for intuitive understanding.

### ⚛️ `fig3.py` – Hybrid Quantum-Classical Pipeline

Illustrates a hybrid framework integrating classical and quantum computing for molecular drug discovery:
- Classical preprocessing feeds into quantum circuits.
- Hybrid optimization refines results.
- Platform/tool labels (e.g., Rosetta, IBM Quantum) are shown.
- Final output includes refined molecular structures.

## Requirements

All scripts use the following libraries:
- `matplotlib`
- `seaborn` (only for fig1)
- `pandas`
- `numpy`

Install dependencies using:
```bash
pip install matplotlib seaborn pandas numpy# ai-catalyst-life-sciences
 Supplemental material

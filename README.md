# Early Sepsis Prediction Using Machine Learning and Explainable AI

## Project overview

This research investigates whether routinely collected clinical measurements from a six-hour observation window can predict the operationally defined onset of sepsis within the following six hours among adult ICU patients.

## Dataset

- **Dataset:** MIMIC-IV v3.1
- **Access status:** PhysioNet credentialing and required training approvals completed.
- **Data availability:** Dataset downloaded and stored locally.
- **Data policy:** Restricted patient-level data will remain local and will never be uploaded to the public repository.

## Planned methodology

1. Define the eligible adult ICU cohort.
2. Implement and document the Sepsis-3 outcome definition.
3. Construct six-hour observation windows and prediction labels.
4. Extract and validate candidate clinical features.
5. Split data by patient to avoid patient-level leakage.
6. Train logistic regression, Random Forest, and XGBoost models.
7. Evaluate discrimination, precision, sensitivity, calibration, and alert burden.
8. Use SHAP to explain model predictions.

## Project structure

- `sql/` — SQL queries for cohort and feature extraction
- `src/` — Python implementation
- `results/` — Evaluation outputs and visualizations
- `research_protocol.md` — Research question and methodology
- `literature_review.md` — Literature and reference notes
- `dataset_dictionary.md` — Dataset tables and fields
- `feature_dictionary.md` — Candidate model features
- `cohort_definition.md` — Cohort and label rules
- `study_decision_log.md` — Key methodological decisions
- `requirements.txt` — Python package dependencies

## Current status

- Research documentation prepared.
- Python virtual environment configured.
- Core Python libraries installed.
- PhysioNet credentialing and CITI training review pending.
- No model results have been generated.

## Reproducibility

Activate the virtual environment and install the listed dependencies using:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Important limitation

This is a retrospective research project. Predictive performance, generalizability, and clinical usefulness must be evaluated using the authorized dataset before any conclusions can be drawn.

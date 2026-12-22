# Early Sepsis Prediction Using Machine Learning and Explainable AI

## Research objective

Develop and internally evaluate machine-learning models that predict sepsis onset within six hours using routinely collected clinical measurements available before the prediction time, using MIMIC-IV v3.1.

## Primary research question

Can routinely collected clinical measurements from a six-hour observation window predict the operationally defined onset of sepsis within the following six hours among adult ICU patients?

## Dataset

MIMIC-IV v3.1. Required PhysioNet credentialing, training approval, and Data Use Agreement requirements have been completed. The dataset has been downloaded for authorized research use.

## Proposed methods

1. Define an eligible adult ICU cohort.
2. Adopt and document a reproducible Sepsis-3-based outcome definition.
3. Construct prediction windows using only information available at each prediction time.
4. Develop a patient-level training, validation and test split.
5. Train logistic regression, Random Forest and XGBoost models.
6. Evaluate discrimination, precision, sensitivity, calibration and alert burden.
7. Apply SHAP to the selected model for global and individual prediction explanations.
8. Document leakage checks, missing-data handling, limitations and reproducibility details.

## Primary prediction horizon

Six hours.

## Secondary prediction horizons

Two, twelve and twenty-four hours, subject to feasibility and a pre-specified analysis plan.

## Main methodological safeguards

- Patient-level separation across data splits.
- No post-prediction-time features.
- Explicit review of possible overlap between outcome-defining variables and model inputs.
- Preprocessing fitted on training data only.
- Model selection without using held-out test results.
- SHAP explanations interpreted as model attribution, not causation.

## Current status

PhysioNet access approved and MIMIC-IV v3.1 downloaded. Research design and literature review prepared. Cohort construction, data validation and model development are in progress.

## Important limitation

This is a retrospective model-development study. Internal evaluation alone cannot establish clinical effectiveness or readiness for deployment.

# Cohort Definition — Early Sepsis Prediction

## 1. Purpose

This document describes the proposed population, eligibility criteria, unit of analysis, and time boundaries for the early sepsis prediction study using MIMIC-IV v3.1.

The cohort definition is provisional. Final rules will be confirmed after reviewing the dataset documentation, the Sepsis-3 reference implementation, and the feasibility of constructing prediction windows without temporal leakage.

## 2. Target Population

- **Database:** MIMIC-IV v3.1.
- **Setting:** Intensive care units (ICUs).
- **Target population:** Adult ICU patients.
- **Prediction task:** Estimate whether an eligible patient will meet the study's operational definition of sepsis during the six hours following a prediction time.
- **Outcome reference:** The Sepsis-3 implementation in the MIT-LCP MIMIC Code Repository.

## 3. Data Sources Proposed

- `hosp.patients` — patient demographic information.
- `hosp.admissions` — hospital admission information.
- `icu.icustays` — ICU stay identifiers and admission/discharge times.
- `icu.chartevents` — candidate ICU vital-sign measurements.
- Additional laboratory and microbiology tables may be used after their relevance, timestamps, and availability have been verified.

Only the tables and fields needed for the approved research question will be included.

## 4. Proposed Unit of Analysis

The intended prediction unit is an **eligible prediction time within an ICU stay**, rather than automatically treating every patient or every ICU stay as a single prediction.

Each prediction record will eventually need:

- Patient identifier (`subject_id`).
- Hospital admission identifier (`hadm_id`), where applicable.
- ICU stay identifier (`stay_id`).
- Prediction time (`t`).
- Features constructed from the six-hour observation window before `t`.
- An outcome label for the following six-hour prediction horizon.

The final method for selecting prediction times and handling repeated windows remains undecided.

## 5. Proposed Eligibility Criteria

### Potential inclusion criteria

- The record belongs to an ICU stay in MIMIC-IV v3.1.
- The patient meets the final adult-age criterion.
- The prediction time falls within the ICU stay.
- The required observation window precedes the prediction time.
- The available information is sufficient to construct the required features and determine the outcome label.

### Potential exclusion criteria

- Prediction windows that extend outside the eligible ICU stay.
- Windows without sufficient information to determine the outcome reliably.
- Windows where required predictor information occurs after the prediction time.
- Windows that cannot be assigned a defensible positive or negative outcome label.

These criteria are provisional. Missing measurements alone will not automatically exclude a patient; the handling of missingness must be decided separately.

## 6. Prediction Timeline

Let `t` represent a prediction time.

- **Observation window:** `t − 6 hours` to `t`.
- **Prediction horizon:** after `t` through the next six hours.
- **Positive label:** the operationally defined sepsis onset occurs within the prespecified future horizon.
- **Negative label:** no qualifying onset occurs during the horizon and sufficient follow-up exists to determine this reliably.

The exact boundary conventions, onset timestamp, and handling of events occurring at `t` must be specified before implementation.

## 7. Important Cohort Decisions Still Pending

- Define and verify the adult-age criterion using the MIMIC-IV v3.1 documentation.
- Determine how to identify patients who already meet the operational sepsis definition at or before `t`.
- Decide whether the study includes only the first eligible ICU stay per patient or multiple stays.
- Decide how to select prediction times and whether overlapping windows are permitted.
- Define handling of ICU discharge, death, transfer, and incomplete follow-up during the prediction horizon.
- Verify how the Sepsis-3 reference implementation assigns its operational onset timestamp.
- Determine how to avoid leakage between the observation window, outcome definition, and predictors.
- Define patient-level training, validation, and test separation.

No final exclusion rule will be adopted without a methodological justification.

## 8. Validation and Reproducibility

- Keep all records from the same `subject_id` in a single data split.
- Document cohort counts at each selection stage after authorized data access.
- Record exclusions and their reasons.
- Verify time ordering and identifier linkage.
- Document all changes to the cohort definition before final model evaluation.

## 9. Current Status

**Status:** Provisional design drafted; cohort rules not yet finalized.

**Access status:** PhysioNet credentialing review is pending. No restricted patient-level data have been extracted for this step.

**Next review:** Finalize the outcome-label rules and temporal-leakage safeguards before writing cohort-extraction SQL.

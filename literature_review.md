# Literature Review — Early Sepsis Prediction and Explainable AI

## 1. Purpose

Review existing research on:

- Early prediction of sepsis onset in ICU patients.
- Machine-learning models using routinely collected clinical data.
- MIMIC-IV and related critical-care datasets.
- Explainable AI, especially SHAP.
- Data leakage, validation, class imbalance, and clinical alert burden.

## 2. Primary research question

Can routinely collected clinical measurements from a six-hour observation window predict the operationally defined onset of sepsis within the following six hours among adult ICU patients?

## 3. Literature search strategy

Databases and sources:

- PubMed
- Google Scholar
- PubMed Central
- Official MIMIC Code Repository
- TRIPOD+AI reporting guideline

Search terms:

- MIMIC-IV early sepsis prediction machine learning
- ICU sepsis onset prediction prediction horizon
- Sepsis prediction XGBoost SHAP
- Clinical prediction model data leakage temporal validation
- Sepsis-3 operational definition MIMIC-IV

## 4. Literature matrix

For each paper, record:

- Full citation and DOI or URL
- Research objective
- Dataset and study population
- Sepsis or septic-shock definition
- Observation window and prediction horizon
- Features and preprocessing
- Models compared
- Validation and data-splitting strategy
- Evaluation metrics
- Explainability method
- Main findings
- Limitations
- Relevance to our project

## 5. Initial sources to review

### Notes from Source 1 — Official MIMIC Sepsis-3 implementation

**Source:** MIT-LCP MIMIC Code Repository  
**File:** `mimic-iv/concepts/sepsis/sepsis3.sql`  
**URL:** https://github.com/MIT-LCP/mimic-code/blob/main/mimic-iv/concepts/sepsis/sepsis3.sql

**Purpose**

- The SQL creates an operational definition of Sepsis-3 onset within an ICU stay.
- It identifies records with a SOFA score of at least 2 and links them to suspected-infection information.

**How the implementation works**

- It reads SOFA scores and their associated start and end times.
- It considers SOFA records ending between 48 hours before and 24 hours after the suspected-infection time.
- It uses `ROW_NUMBER()` partitioned by ICU stay (`stay_id`) to select the first row according to the ordering of suspected-infection, antibiotic, culture, and SOFA times.
- The resulting record includes the SOFA score, its component scores, infection-related timestamps, and the `sepsis3` indicator.

**Assumptions and limitations**

- The implementation assumes a baseline SOFA score of zero before ICU admission.
- It notes that some SOFA variables are collected only in the ICU, so this implementation defines onset within the ICU rather than reliably identifying onset before ICU admission.
- Culture timestamps may contain a date rather than an exact time.

**Relevance to our project**

- We must use a clearly documented and reproducible outcome definition.
- We must inspect how the reference SQL selects timestamps rather than treating every timestamp as the exact biological onset of sepsis.
- We must prevent features measured after our prediction time from entering the model.
- We must check for target leakage because SOFA-related information contributes to the outcome definition.
- We should document limitations caused by the baseline SOFA assumption and uncertainty in event timing.

**Important question still to resolve**

- What exact timestamp will represent the operational onset in our prediction dataset, and how will we ensure every feature was available before the prediction time?

### Notes from Source 2 — TRIPOD+AI reporting guideline

**Citation:** Collins GS et al. _TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods._ BMJ. 2024;385:e078378.  
**URL:** https://www.bmj.com/content/385/bmj-2023-078378

**Purpose and scope**

- TRIPOD+AI provides minimum reporting recommendations for studies that develop or evaluate clinical prediction models.
- It applies to regression and machine-learning approaches, including Random Forest and other AI-based methods.
- The main checklist contains 27 items and 52 subitems.
- It supersedes the original 2015 TRIPOD checklist.

**Key points from the checklist tables**

1. **Title and abstract**
   - Identify the study as model development, model evaluation, or both.
   - State the target population and outcome being predicted.
   - Include the essential study methods and performance results in the abstract.

2. **Introduction and objectives**
   - Explain the clinical context and rationale for developing the model.
   - Describe the target population and intended purpose.
   - Discuss relevant existing models and known health inequalities.
   - State the study objectives clearly.

3. **Methods**
   - Describe the data sources, eligibility criteria, and setting.
   - Define the outcome and prediction horizon precisely.
   - Describe candidate predictors, model types, preprocessing, and model-building steps.
   - Explain how internal validation is performed.
   - Specify performance measures, including discrimination, calibration, and clinical utility where appropriate.

4. **Results**
   - Report participant selection and the characteristics of the study population.
   - Describe missing data and how they were handled.
   - Report model performance using appropriate measures and uncertainty estimates.
   - Present relevant model details and any subgroup evaluations that were performed.

5. **Discussion and transparency**
   - Explain the main findings in context.
   - Discuss limitations, potential bias, and generalisability.
   - Explain the implications without overstating clinical usefulness.
   - Report relevant open-science information, such as protocol, registration, code or data availability, and funding, as applicable.

**Relevance to our project**

- We should use the checklist from the beginning, not only when writing a final report.
- We need a reproducible description of the cohort, outcome, prediction horizon, features, model development, and validation.
- We should evaluate discrimination, calibration, and clinically relevant alert burden rather than relying on accuracy alone.
- We must report limitations honestly and distinguish retrospective model performance from demonstrated clinical benefit.

**Important distinction**

- TRIPOD+AI is a reporting guideline. Following it does not automatically make a model unbiased, accurate, or clinically useful.

### Source 3 — Related study on septic-shock prediction

Title:
Early prediction of septic shock in ICU patients using machine learning: development, external validation, and explainability with SHAP.

Journal:
International Journal of Medical Informatics. 2026;206:106169.

DOI:
https://doi.org/10.1016/j.ijmedinf.2025.106169

Purpose:
Examine an adjacent application of machine learning and SHAP in critical care.

Important distinction:
Predicting septic shock among patients with sepsis is not the same as predicting initial sepsis onset. Do not directly compare their reported results with our planned outcome.

## 6. Evidence summary

Complete this section only after reviewing the papers.

### What is already established?

- To be completed from reviewed sources.

### What methods are commonly used?

- To be completed from reviewed sources.

### What limitations do prior studies report?

- To be completed from reviewed sources.

### What potential research gap remains?

- To be determined after a systematic comparison of relevant studies. Do not assume novelty before completing this review.

## 7. Decisions for our study

- Primary prediction horizon: 6 hours (proposed).
- Secondary horizons: 2, 12, and 24 hours (proposed).
- Baseline model: logistic regression.
- Additional models: Random Forest and XGBoost.
- Explainability: SHAP.
- Validation: patient-level separation.
- Primary outcome definition: pending detailed review.
- Final feature list: pending data dictionary and leakage audit.

## 8. Research log

| Date       | Activity                       | Findings                   | Next action                                     |
| ---------- | ------------------------------ | -------------------------- | ----------------------------------------------- |
| 2026-10-10 | Created literature-review plan | Initial sources identified | Read Source 1 and record its timing assumptions |

## 9. Prediction timeline and leakage audit

### Proposed timeline

Let `t` be the prediction time.

- **Observation window:** the six hours immediately before `t`.
- **Prediction time:** `t`, when the model would produce its prediction.
- **Prediction horizon:** the six hours immediately after `t`.
- **Positive label:** an eligible ICU observation whose operationally defined sepsis onset occurs after `t` and within the next six hours.
- **Negative label:** an eligible ICU observation with no qualifying onset during the prediction horizon, subject to the final cohort and censoring rules.

### Rules to investigate before implementation

- Exclude measurements that were not available by prediction time `t`.
- Prevent information from after `t` from entering feature engineering, imputation, scaling, or other preprocessing.
- Audit SOFA components and infection-related variables for overlap with the outcome definition.
- Decide how to handle patients who already meet the sepsis definition at prediction time.
- Define how repeated prediction windows from the same ICU stay will be handled.
- Split data by patient (`subject_id`) so the same patient cannot appear in both training and test sets.
- Finalise the label, time-window, and censoring rules before evaluating model performance.

**Status:** Proposed design only. The exact onset timestamp, eligible cohort, and negative-label rules remain to be finalised after auditing the reference implementation and available data.

## 10. Outcome-label design — working draft

### 10.1 Unit of prediction

The proposed unit is an eligible prediction time within an adult ICU stay. Each example will contain clinical information from the six hours before prediction time `t`.

### 10.2 Illustrative examples

Suppose the prediction time is 12:00.

| Situation                                                          | Proposed interpretation                                      |
| ------------------------------------------------------------------ | ------------------------------------------------------------ |
| Qualifying sepsis onset at 15:00                                   | Positive label: onset occurs within the next six hours       |
| Qualifying sepsis onset at 10:00                                   | Not a future-onset positive: onset precedes prediction time  |
| No qualifying onset by 18:00, with sufficient observable follow-up | Potential negative label, subject to final eligibility rules |
| ICU stay ends or follow-up becomes unavailable before 18:00        | Do not automatically label negative; define a censoring rule |

### 10.3 Rules that must be finalised

- **Outcome timestamp:** Define precisely which timestamp from the reference Sepsis-3 implementation represents onset for this study.
- **Already-established sepsis:** Decide whether prediction windows at or after the operational onset are excluded.
- **Positive examples:** Require qualifying onset strictly after prediction time and within the prespecified six-hour horizon.
- **Negative examples:** Require no qualifying onset during the horizon and sufficient information to establish the outcome.
- **Incomplete follow-up:** Define how ICU discharge, death, transfer, and missing records affect eligibility and labels.
- **Repeated windows:** Decide how often prediction examples are generated and how overlapping windows are handled.
- **Patient separation:** Keep all examples from the same `subject_id` within one data split.

### 10.4 Status

These are proposed design rules, not a final implementation. Finalise them after examining the reference SQL, the relevant MIMIC-IV tables, and the available timestamps. Document any deviations from the reference definition.

### Timestamp caution — Sepsis-3 outcome

The MIT-LCP reference SQL uses both `suspected_infection_time` and `sofa_time`. The latter is derived from the SOFA interval's `endtime`, described in the SQL as the latest time at which the SOFA score is valid.

These timestamps may differ. The reference query selects a row using an ordering of suspected-infection, antibiotic, culture, and SOFA times. Its selected row should not automatically be interpreted as a precise biological onset time.

**Decision status:** The operational timestamp used to label future sepsis onset is not finalized.

Before assigning prediction labels, inspect the reference implementation and document:

- Which timestamp or combination of timestamps will define the operational event time.
- The clinical and methodological justification for that choice.
- Whether the event time can be established without using information unavailable at the prediction time.
- How cases with uncertain or insufficiently precise timing will be handled.

The primary prediction horizon remains provisionally six hours. Final positive and negative labels depend on resolving this timestamp decision and the follow-up rules.

### Handling patients who may already have sepsis

**Objective:** Predict future operational sepsis onset rather than identify cases that have already met the study's outcome definition.

#### Provisional eligibility rule

- If the selected operational sepsis event time is at or before prediction time `t`, that prediction window will not be treated as a positive future-onset example.
- If the event occurs after `t` and within the defined six-hour horizon, the window may qualify as positive, subject to the final timestamp and eligibility rules.
- If no qualifying event occurs during the horizon, a negative label requires sufficient follow-up and reliable outcome ascertainment.
- If the available timestamps do not establish whether the event occurred before or after `t`, mark the window as indeterminate for the primary analysis until a defensible handling rule is defined.

#### Important distinction

A patient may have infection, organ dysfunction, or clinical suspicion before the operational timestamp produced by the reference implementation. Therefore, the timestamp alone should not be assumed to establish the exact biological beginning of sepsis.

The primary study must clearly state that it predicts the chosen operational outcome, not necessarily the true biological onset.

#### Decisions still pending

- Finalize the operational event timestamp.
- Decide whether to exclude only windows at or after the operational event time, or also impose a pre-onset washout period.
- Determine how to handle uncertain timestamps and patients with prior sepsis episodes.
- Verify that predictors do not include information recorded after prediction time `t`.
- Document the number of eligible, excluded, and indeterminate windows after authorized data access.

**Status:** Provisional rule; not yet implemented or validated.

### Prediction-window boundaries and follow-up

**Status:** Proposed timeline; implementation pending.

#### 1. Prediction time

Let `t` be the prediction time.

The model may use only information that would be available to the prediction system at `t`. A measurement's chart timestamp alone may not prove that the value was available to the system at that time; availability rules must be defined.

#### 2. Observation window

The intended observation window is the six hours immediately before prediction time `t`.

Conceptually:

`t − 6 hours < measurement time ≤ t`

This is a proposed boundary convention. It must be applied consistently when constructing features and documenting timestamp precision.

#### 3. Prediction horizon

The intended prediction horizon is:

`t < operational event time ≤ t + 6 hours`

A qualifying event exactly at `t` is not a future event under this convention.

#### 4. ICU stay boundaries

A prediction window is not eligible if its required observation window extends outside the permitted ICU observation period.

If the ICU stay ends before `t + 6 hours`, the outcome cannot automatically be labelled negative. The window requires a predefined follow-up rule; otherwise, it should be considered ineligible or indeterminate for the primary analysis.

Death, discharge, transfer, and other events that prevent reliable outcome ascertainment must be handled according to a prespecified rule.

#### 5. Temporal-leakage checks

- No feature may use a measurement that becomes available after `t`.
- Outcome construction must not accidentally place future information in the predictor set.
- The observation window and prediction horizon must not overlap.
- Timestamp precision and missing event times must be documented.
- The final rules must be tested on sample records after authorized data access.

#### Decisions still pending

- Whether prediction times will be hourly or selected by another reproducible schedule.
- Whether a full six-hour observation window is mandatory.
- How measurement availability will be established.
- How to handle ICU stays that end before the horizon finishes.
- How to handle death and transfer during the horizon.
- Whether repeated prediction windows will be retained.

No SQL implementation or final labelling will be considered validated until these decisions are resolved.

### Proposed prediction-time sampling schedule

**Status:** Recommended starting design; pending feasibility checks.

#### Proposed choices

- **Observation-window length:** Six hours.
- **Prediction-time schedule:** Hourly candidate times within eligible ICU stays.
- **Prediction horizon:** Six hours after each prediction time.
- **History requirement:** Require a complete six-hour time interval before the prediction time. Do not require every candidate variable to have a measurement in every hour.
- **Repeated windows:** Permit overlapping windows, subject to the final eligibility and labelling rules.
- **Missing measurements:** Define missingness handling separately; do not automatically exclude a window solely because one candidate variable is unmeasured.
- **Data splitting:** Keep all records from the same patient (`subject_id`) in one data split.

#### Rationale

Hourly candidate times provide a reproducible schedule and allow risk to be assessed repeatedly during an ICU stay. A six-hour observation window and six-hour prediction horizon align with the current primary research question.

Overlapping windows are statistically dependent and must not be treated as independent patients. Patient-level separation is therefore essential for model evaluation.

A complete observation interval does not mean that every variable must be measured throughout that interval. The amount and timing of missing data must be described and handled using a prespecified strategy.

#### Feasibility checks before implementation

- Confirm that prediction times can be generated consistently from ICU admission and discharge timestamps.
- Verify that the six-hour observation interval lies within the eligible ICU stay.
- Check that predictor information was available by each prediction time.
- Apply the final operational sepsis timestamp and follow-up rules before assigning labels.
- Count eligible and excluded windows after authorized data access.
- Reassess the schedule if the resulting cohort is too small or the timing assumptions are not defensible.

**Decision:** Use hourly candidate times with a six-hour observation window as the provisional primary design. Finalize only after feasibility and leakage checks.

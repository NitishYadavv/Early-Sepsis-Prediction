# Study Decision Log — Early Sepsis Prediction

## Purpose

Track the major methodological decisions for the MIMIC-IV v3.1 early sepsis prediction study. Record the rationale, evidence, and status of each decision before implementation.

## 1. Current provisional design

| Item                       | Current proposal                                           | Status                           |
| -------------------------- | ---------------------------------------------------------- | -------------------------------- |
| Dataset                    | MIMIC-IV v3.1                                              | Access approval pending          |
| Population                 | Adult ICU patients                                         | Adult-age rule to verify         |
| Primary outcome            | Operationally defined Sepsis-3 onset                       | Timestamp decision pending       |
| Observation window         | Six hours before prediction time                           | Provisional                      |
| Prediction schedule        | Hourly candidate times                                     | Provisional                      |
| Primary prediction horizon | Six hours after prediction time                            | Provisional                      |
| Secondary horizons         | 2, 12, and 24 hours                                        | Exploratory; feasibility pending |
| Candidate models           | Logistic regression, Random Forest, XGBoost                | Proposed                         |
| Explainability             | SHAP for global and individual explanations                | Proposed                         |
| Validation                 | Patient-level training, validation, and test separation    | Proposed                         |
| Missing data               | Prespecified, documented handling strategy                 | Pending                          |
| Clinical utility           | Not established by retrospective internal evaluation alone | Limitation acknowledged          |

## 2. Decisions requiring evidence or justification

### D1. Operational sepsis timestamp

- **Question:** Which timestamp from the Sepsis-3 reference implementation defines the event time for prediction labels?
- **Why it matters:** The suspected-infection and SOFA-related timestamps may differ.
- **Required action:** Inspect the SQL logic and document the selected timestamp and its limitations.
- **Status:** Open.

### D2. Patients already septic

- **Question:** Which prediction windows should be excluded when the operational event has already occurred?
- **Required action:** Specify the rule, including uncertain timestamps and prior episodes.
- **Status:** Open.

### D3. Observation and prediction boundaries

- **Question:** How will window boundaries, timestamp precision, and information availability be enforced?
- **Required action:** Verify that features are available by prediction time and the future outcome horizon does not overlap the observation window.
- **Status:** Open.

### D4. Incomplete follow-up

- **Question:** How will discharge, death, transfer, or an ICU stay ending before the prediction horizon is complete be handled?
- **Required action:** Define when an outcome can reliably be labelled negative and when a window is ineligible or indeterminate.
- **Status:** Open.

### D5. Feature construction

- **Question:** Which predictors, units, aggregation statistics, and missing-data methods will be used?
- **Required action:** Verify item definitions and document all preprocessing decisions.
- **Status:** Open.

### D6. Evaluation

- **Question:** How will discrimination, calibration, sensitivity, precision, and false-alert burden be evaluated?
- **Required action:** Predefine the metrics and model-selection procedure without using held-out test results for tuning.
- **Status:** Open.

## 3. Access and implementation status

PhysioNet credentialing and training review are pending. Do not access restricted patient-level data until the required approvals are in place.

Research design, public documentation review, and reference-code inspection can continue while access is pending.

## 4. Change log

Record each substantive change with:

- Date
- Decision or change
- Reason and supporting evidence
- Impact on the research question, cohort, labels, or evaluation
- Whether the protocol and related documents were updated

**Current status:** Study design in progress. No final cohort extraction or model evaluation has been completed.

## 5. Reference SQL audit — Sepsis-3

**Source:** MIT-LCP MIMIC Code Repository  
https://github.com/MIT-LCP/mimic-code/blob/main/mimic-iv/concepts/sepsis/sepsis3.sql

### What the reference SQL explicitly does

- Selects SOFA records with `sofa_24hours >= 2`.
- Joins SOFA records with suspected-infection records using `stay_id`.
- Restricts the SOFA `endtime` to a range from 48 hours before through 24 hours after `suspected_infection_time`.
- Uses `ROW_NUMBER()` partitioned by `stay_id`.
- Orders rows by `suspected_infection_time`, `antibiotic_time`, `culture_time`, and `endtime`.
- Retains the row with `rn_sus = 1`.
- Outputs `suspected_infection_time`, `sofa_time` (the SOFA `endtime`), and `sofa_score`, among other fields.

### Interpretation and limitations

The SQL describes an operational ICU Sepsis-3 definition based on suspected infection and SOFA criteria. It assumes baseline SOFA was zero before ICU admission and notes that culture timestamps may be dates rather than precise times.

The query outputs multiple timestamps. Its row-selection logic should be examined carefully before defining a single event time for future prediction labels. The selected row should not automatically be interpreted as an exact biological onset time.

### Implications for this study

- The study's operational event timestamp must be justified explicitly.
- The timestamp must be applied consistently to the six-hour prediction horizon.
- The outcome definition and candidate predictors must be audited for temporal leakage.
- The study must distinguish reproducing the reference implementation from modifying it for a different prediction task.

### Status

**Reference code inspected; final event-time and label rules remain open.**

No patient-level data extraction or label generation has been performed.

## 6. Event-time definition comparison

### Candidate A — Suspected-infection timestamp

Use `suspected_infection_time` as the candidate operational event time.

- **Meaning:** The timestamp associated with suspected infection in the reference implementation.
- **Advantage:** Directly represents the infection-suspicion component.
- **Limitation:** May precede or follow the documentation of organ dysfunction required by the operational definition.

### Candidate B — SOFA timestamp

Use `sofa_time` as the candidate operational event time.

- **Meaning:** The `endtime` of the SOFA interval selected by the reference implementation.
- **Advantage:** Directly relates to the timing of the qualifying SOFA interval.
- **Limitation:** The SOFA interval may overlap or fall on either side of the suspected-infection timestamp; its end time is not necessarily the exact onset of organ dysfunction.

### Candidate C — Later of the two timestamps

Use the later of `suspected_infection_time` and `sofa_time` as a candidate operational event time.

- **Meaning:** Both the infection-suspicion timestamp and the selected SOFA interval's end time have occurred by the candidate event time.
- **Potential advantage:** Provides a conservative candidate for requiring both timestamped components to have occurred.
- **Limitation:** It modifies the reference implementation's timing interpretation and does not establish a biologically exact onset. Its validity and effect on prediction performance require evaluation.

### Comparison plan

Before choosing a primary definition:

1. Verify the exact SQL logic and the meaning of each timestamp.
2. Check timestamp precision and missingness.
3. Determine whether the candidate definition can be applied consistently at each prediction time.
4. Assess possible temporal leakage between predictor availability and outcome construction.
5. If feasible, compare candidate definitions in a prespecified sensitivity analysis.
6. Document the selected definition and its limitations in the protocol.

**Current decision:** No candidate selected. The primary event-time definition remains open.

## 7. Maintainer guidance on the operational event time

### Source

MIT-LCP MIMIC Code Repository issue discussion:

https://github.com/MIT-LCP/mimic-code/issues/950

### Finding

In a discussion dated March 17, 2021, a MIMIC-code maintainer explained that there is no perfect onset timestamp because suspected-infection information may occur before or after organ-failure documentation.

The maintainer expressed a preference for `sofa_time` as an onset-time choice because it is based on physiology.

### Implication for this study

This supports evaluating `sofa_time` as the primary candidate for the operational event time. It does not establish an exact biological onset, nor does it automatically settle the labelling rules for a six-hour-ahead prediction task.

Before finalizing the choice, we must verify:

- How the timestamp behaves relative to prediction time.
- Whether the outcome and predictor definitions create temporal leakage.
- How windows with uncertain or incomplete follow-up will be labelled.
- Whether alternative timestamp choices should be evaluated in a sensitivity analysis.

### Provisional recommendation

**Candidate B (`sofa_time`) is the leading candidate for the primary operational event timestamp**, based on the maintainer's guidance. Final adoption remains pending a documented leakage and feasibility review.

### Status

Evidence reviewed; final outcome-label implementation not yet approved.

## 8. Predictor–outcome overlap and temporal-leakage audit

### Purpose

Assess whether candidate predictors reveal information used to construct the operational Sepsis-3 outcome or contain information unavailable at prediction time.

### Reference outcome components

The MIT-LCP Sepsis-3 SQL selects the total SOFA score and the following components:

- Respiration
- Coagulation
- Liver
- Cardiovascular
- Central nervous system (CNS)
- Renal

The reference implementation uses SOFA >= 2 alongside suspected infection to define the operational outcome.

### Candidate predictors requiring review

| Candidate predictor                    | Potential concern                                                                                          | Planned action                                                                |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Respiratory rate and oxygen saturation | May correlate with respiratory dysfunction; not by themselves equivalent to the SOFA respiratory component | Check timestamps, definitions, and availability                               |
| Blood pressure                         | May correlate with cardiovascular dysfunction                                                              | Check measurement timing and whether treatment-related variables are included |
| Creatinine                             | Contributes to renal SOFA scoring                                                                          | Review timing and overlap with the outcome definition                         |
| Platelet count                         | Contributes to coagulation SOFA scoring                                                                    | Review timing and overlap with the outcome definition                         |
| Bilirubin                              | Contributes to liver SOFA scoring                                                                          | Review timing and overlap with the outcome definition                         |
| Other laboratory measurements          | May correlate with organ dysfunction or be measured after clinical deterioration                           | Review individually before inclusion                                          |

### Required safeguards

1. Construct predictors exclusively from information available by prediction time `t`.
2. Do not use the future SOFA score, future SOFA components, or future outcome timestamps as predictors.
3. Review the source and timestamp of every candidate feature.
4. Distinguish legitimate pre-prediction clinical information from direct leakage.
5. Document exclusions, transformations, and any sensitivity analyses.
6. Avoid claiming that removing correlated predictors automatically eliminates all leakage.

### Important distinction

A predictor being part of, or correlated with, the clinical process used to define the outcome does not automatically make it invalid. Measurements available before prediction time may legitimately help predict future deterioration.

The main concerns are future information, circular label construction, and an evaluation design that overstates predictive performance.

### Status

Audit documented; final predictor inclusion decisions remain pending. No patient-level data have been accessed or analysed for this audit.

## 9. Consolidated study-design readiness checklist

This checklist consolidates the remaining decisions required before cohort extraction and model development. Items already documented elsewhere are referenced rather than repeated in full.

### A. Outcome and cohort

- [ ] Confirm the primary operational sepsis timestamp using the reference SQL and documented rationale.
- [ ] Finalize positive, negative, and indeterminate outcome-label rules.
- [ ] Define eligibility for adult patients and ICU stays.
- [ ] Specify how already-septic patients, prior episodes, and uncertain event times are handled.
- [ ] Define follow-up requirements for ICU discharge, transfer, and death.

### B. Prediction windows and features

- [ ] Confirm hourly candidate prediction times and the six-hour observation window.
- [ ] Confirm the six-hour primary prediction horizon.
- [ ] Establish measurement-availability rules, not just chart-time rules.
- [ ] Finalize candidate features, units, aggregation statistics, and physiological plausibility checks.
- [ ] Document missing-data handling and any justified feature exclusions.
- [ ] Audit SOFA-related predictors and other possible sources of outcome leakage.

### C. Model development and evaluation

- [ ] Specify patient-level training, validation, and held-out test separation.
- [ ] Define the preprocessing and missing-data pipeline using training data only where applicable.
- [ ] Prespecify model-selection procedures and evaluation metrics.
- [ ] Evaluate discrimination, precision-recall performance, sensitivity, calibration, and false-alert burden.
- [ ] Specify uncertainty estimation and any planned sensitivity analyses.
- [ ] Define how SHAP explanations will be generated and interpreted without causal claims.

### D. Reproducibility and reporting

- [ ] Record cohort counts, exclusions, and data-quality checks.
- [ ] Document software versions, feature definitions, model settings, and random seeds where applicable.
- [ ] Report limitations, uncertainty, and the retrospective nature of the study.
- [ ] Align the final report with the TRIPOD+AI reporting guideline.

### E. Approval and implementation gate

- [ ] Confirm required PhysioNet access and training approvals before restricted data access.
- [ ] Finalize and document the primary outcome definition before generating labels.
- [ ] Review the complete protocol for consistency before implementing cohort-extraction SQL.

**Current status:** Research design in progress. The checklist is not evidence that the study has passed these checks. Items will be marked complete only when the relevant decision or verification has actually been performed.

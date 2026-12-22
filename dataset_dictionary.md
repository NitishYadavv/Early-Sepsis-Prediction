# Dataset Dictionary — MIMIC-IV v3.1

## 1. Purpose

Identify the MIMIC-IV tables, identifiers, clinical measurements, and timestamps required for the early sepsis prediction project.

## 2. Database modules

- `hosp`: Hospital-wide clinical records.
- `icu`: Intensive-care clinical records.

## 3. Core identifiers

| Identifier   | Description                          |
| ------------ | ------------------------------------ |
| `subject_id` | Unique patient identifier            |
| `hadm_id`    | Unique hospital-admission identifier |
| `stay_id`    | Unique ICU-stay identifier           |

All observations belonging to the same patient must remain in the same training, validation, or test partition.

## 4. Candidate tables

| Module | Table              | Purpose in our research                                  |
| ------ | ------------------ | -------------------------------------------------------- |
| hosp   | patients           | Patient demographics and age-related information         |
| hosp   | admissions         | Hospital admission and discharge information             |
| icu    | icustays           | ICU entry time, exit time, and stay identifiers          |
| icu    | chartevents        | Charted vital signs and other ICU measurements           |
| icu    | d_items            | Descriptions of ICU measurement item IDs                 |
| hosp   | labevents          | Laboratory test results                                  |
| hosp   | d_labitems         | Descriptions of laboratory test item IDs                 |
| hosp   | microbiologyevents | Microbiology information relevant to suspected infection |
| icu    | inputevents        | ICU treatment and fluid input information                |
| icu    | outputevents       | Patient output measurements, including urine output      |

These are candidate tables. The final list will depend on the selected features and the operational Sepsis-3 outcome definition.

## 5. Candidate clinical predictors

### Vital signs

- Heart rate
- Respiratory rate
- Systolic and diastolic blood pressure
- Mean arterial pressure
- Body temperature
- Oxygen saturation (SpO2)

### Laboratory measurements

- White blood cell count
- Platelet count
- Creatinine
- Bilirubin
- Lactate

### Demographic variables

- Age
- Sex

These are candidate features, not the final approved feature set. We must check their availability, missingness, units, and potential overlap with the outcome definition.

## 6. Important timestamps

- `intime`: ICU admission time.
- `outtime`: ICU discharge time.
- `charttime`: Time associated with a clinical measurement or observation.
- `storetime`: Time a record was entered or validated in the system.

**Research rule:** A feature must be available by prediction time. A measurement's `charttime` alone may not establish when the result became available; `storetime` and other relevant timestamps must also be considered.

## 7. Data-quality and leakage checks

- Confirm table joins and identifier relationships.
- Check missing measurements and units.
- Identify clinically implausible values.
- Verify measurement timestamps and availability.
- Investigate duplicated or overlapping measurements.
- Audit predictors that also contribute to the Sepsis-3 outcome.
- Prevent any future information from entering model inputs.

## 8. Official documentation

MIMIC-IV v3.1:
https://physionet.org/content/mimiciv/3.1/

Schema overview:
https://mimic.mit.edu/docs/iv/about/schema-overview.html

ICU chart events:
https://mimic.mit.edu/docs/iv/modules/icu/chartevents.html

## 9. Current status

- Database structure: initial review completed.
- Candidate tables: identified.
- Final item IDs: pending.
- Outcome timestamp: pending.
- Final feature set: pending.
- Restricted patient-level data access: pending PhysioNet approval.

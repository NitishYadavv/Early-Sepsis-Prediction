# Feature Dictionary — Early Sepsis Prediction

## 1. Purpose

Document candidate model features, their source tables, item IDs, units, and data-quality checks before extracting patient-level data.

## 2. Initial vital-sign candidates

Reference: MIT-LCP MIMIC Code Repository, `mimic-iv/concepts/measurement/vitalsign.sql`.

| Feature                      | Candidate item IDs     | Source          |
| ---------------------------- | ---------------------- | --------------- |
| Heart rate                   | 220045                 | icu.chartevents |
| Systolic blood pressure      | 220179, 220050, 225309 | icu.chartevents |
| Diastolic blood pressure     | 220180, 220051, 225310 | icu.chartevents |
| Mean blood pressure          | 220181, 220052, 225312 | icu.chartevents |
| Respiratory rate             | 220210, 224690         | icu.chartevents |
| Temperature                  | 223761, 223762         | icu.chartevents |
| Peripheral oxygen saturation | 220277                 | icu.chartevents |

These are candidate IDs from the reference query, not a final feature list. Verify their labels, units, and relevance against the documentation for MIMIC-IV v3.1 before use.

## 3. Required fields

From `icu.chartevents`:

- `subject_id`
- `hadm_id`
- `stay_id`
- `itemid`
- `charttime`
- `storetime`
- `valuenum`
- `valueuom`

Use `icu.d_items` to verify item labels and metadata.

## 4. Processing decisions still pending

- Confirm all item IDs and their meanings in the selected MIMIC-IV release.
- Check units and convert compatible temperature measurements to degrees Celsius.
- Define plausible-value filters and document them.
- Define how duplicate measurements at the same time are handled.
- Define the aggregation method within each observation window.
- Confirm whether each measurement was available by prediction time.
- Audit features that overlap with the Sepsis-3 outcome definition.
- Decide how missing measurements are represented and imputed.

## 5. Important limitation

The official vital-sign SQL is a reference for identifying and processing measurements. It does not itself define our six-hour observation windows, prediction labels, or final model features.

## 6. Status

- Candidate vital-sign IDs identified.
- Item metadata verification pending.
- Final units and quality rules pending.
- Data extraction pending PhysioNet approval.

## 7. Reference-code verification log

**Reference:** MIT-LCP MIMIC Code Repository — `mimic-iv/concepts/measurement/vitalsign.sql`

URL: https://github.com/MIT-LCP/mimic-code/blob/main/mimic-iv/concepts/measurement/vitalsign.sql

| Feature          | Reference status          | Notes                                                                            |
| ---------------- | ------------------------- | -------------------------------------------------------------------------------- |
| Heart rate       | Verified in reference SQL | Item ID 220045; query filters values greater than 0 and less than 300            |
| Blood pressure   | Verified in reference SQL | Systolic, diastolic, and mean BP use separate item ID groups                     |
| Respiratory rate | Verified in reference SQL | Item IDs 220210 and 224690; query filters values greater than 0 and less than 70 |
| Temperature      | Verified in reference SQL | Fahrenheit values are converted to Celsius; Celsius values are retained          |
| SpO2             | Verified in reference SQL | Item ID 220277; query filters values greater than 0 and at most 100              |

### Interpretation

The item IDs and filters above are verified against the reference query, not independently validated as the final feature definitions for our study.

The reference query groups measurements by patient, ICU stay, and chart time. It does not create our proposed six-hour observation windows.

### Decisions still pending

- Verify item descriptions and units against the selected MIMIC-IV v3.1 data dictionary.
- Decide whether to retain invasive and non-invasive BP separately.
- Define aggregation statistics for the six-hour observation window.
- Define the rule for when a measurement is considered available to the prediction system.
- Document and justify any changes to the reference filters.

### Status

Reference SQL inspected. Final feature definitions pending.

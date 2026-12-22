
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

stays_path = RAW_DIR / "icustays.csv.gz"
items_path = RAW_DIR / "d_items.csv.gz"

print("\n--- ICU STAYS ---")

stays = pd.read_csv(stays_path, compression="gzip")

print("Rows:", len(stays))
print("Unique patients:", stays["subject_id"].nunique())
print("Unique ICU stays:", stays["stay_id"].nunique())
print("\nColumns:")
print(stays.columns.tolist())

print("\nICU admission date range:")
print("Earliest:", stays["intime"].min())
print("Latest:", stays["intime"].max())

print("\nFirst 5 ICU stays:")
print(stays.head().to_string(index=False))

print("\n--- ITEM DICTIONARY ---")

items = pd.read_csv(items_path, compression="gzip")

vital_ids = [
    220045,  # Heart rate
    220179,  # Systolic blood pressure
    220180,  # Diastolic blood pressure
    220181,  # Mean blood pressure
    220210,  # Respiratory rate
    223762,  # Temperature in Celsius
    220277,  # Oxygen saturation
]

selected = items[items["itemid"].isin(vital_ids)]

print(selected[["itemid", "label", "category", "unitname"]].to_string(index=False))

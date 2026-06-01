import numpy as np
import pandas as pd


def load_raw_clinical_data():
    """Simulates loading raw laboratory data, containing missing values and mixed units."""
    raw_data = {
        "patient_id": [101, 102, 103, 104, 105],
        "test_name": [
            "Glucose",
            "Glucose",
            "Glucose",
            "Glucose",
            "Glucose",
        ],
        "value": [95.0, np.nan, 140.0, 5.2, 110.0],
        "unit": ["mg/dL", "mg/dL", "mg/dL", "mmol/L", "mg/dL"],
    }
    return pd.DataFrame(raw_data)


def normalize_glucose_units(row):
    """Converts glucose values from mg/dL to mmol/L if necessary.

    Formula: mg/dL / 18.0156 = mmol/L
    """
    value = row["value"]
    unit = row["unit"]

    # If the value is missing (NaN), leave it as is
    if pd.isna(value):
        return value

    # Convert mg/dL to mmol/L safely
    if unit == "mg/dL":
        return round(value / 18.0156, 2)
    elif unit == "mmol/L":
        return round(value, 2)

    return value


def pipeline_clean_and_flag_labs(df):
    """Main modular pipeline function to clean data, normalize units, and flag abnormalities."""

    # Step 1: Handle Missing Values
    # Instead of dropping rows (.dropna()), we drop rows only if the core 'value' column is missing.
    df = df.dropna(subset=["value"]).copy()

    # Step 2: Map Variables / Normalize Units across the DataFrame
    # We apply our normalization function row-by-row
    df["normalized_value_mmol_L"] = df.apply(normalize_glucose_units, axis=1)
    df["normalized_unit"] = "mmol/L"

    # Step 3: Flag physiological abnormalities using NumPy conditional mapping
    # Reference criteria: Fasting Glucose > 7.0 mmol/L indicates a hyperglycemic/diabetic range
    condition_hyperglycemia = df["normalized_value_mmol_L"] > 7.0

    df["clinical_flag"] = np.where(
        condition_hyperglycemia, "High (Hyperglycemia)", "Normal"
    )

    return df


# --- EXECUTE THE PIPELINE ---
# 1. Load the data
raw_df = load_raw_clinical_data()
print("--- RAW DATAFRAME ---")
print(raw_df)
print("\n")

# 2. Process the data through the clean pipeline
cleaned_df = pipeline_clean_and_flag_labs(raw_df)
print("--- PROCESSED & NORMALIZED DATAFRAME ---")
print(cleaned_df)

"""
STEP 9.1 – ML DATA VALIDATION & PREPARATION

This script:
1. Loads the ML training dataset
2. Validates required columns
3. Checks missing values
4. Displays label distribution
5. Prepares features (X) and labels (y)

This step ensures ML accuracy before training.
"""

print("prepare_training_data.py started")

import os
import pandas as pd

# Dataset path
DATASET_PATH = os.path.join(
    "dataset", "primary", "ml_training_dataset.csv"
)

# Required columns for ML
REQUIRED_COLUMNS = [
    "users",
    "bandwidth_usage",
    "delay_ms",
    "packet_loss",
    "congestion"
]


def load_and_validate_data():
    print("\nLoading dataset...")

    # Check file existence
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(
            f"Dataset not found at path: {DATASET_PATH}"
        )

    # Load CSV
    df = pd.read_csv(DATASET_PATH)

    print("Dataset loaded successfully")
    print("Total samples:", len(df))

    # Show columns
    print("\nDataset columns:")
    print(list(df.columns))

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]
    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    print("All required columns are present")

    # Check for missing values
    if df.isnull().sum().sum() > 0:
        print("\nMissing values detected:")
        print(df.isnull().sum())
        raise ValueError("Dataset contains missing values")
    else:
        print("No missing values found")

    # Label distribution
    print("\nCongestion label distribution:")
    print(df["congestion"].value_counts())

    # Feature / label split
    X = df[[
        "users",
        "bandwidth_usage",
        "delay_ms",
        "packet_loss"
    ]]
    y = df["congestion"]

    print("\nFeature matrix shape:", X.shape)
    print("Label vector shape:", y.shape)

    print("\nSample features:")
    print(X.head())

    return X, y


# Run only when executed directly
if __name__ == "__main__":
    try:
        X, y = load_and_validate_data()
        print("\nML data preparation completed successfully ✅")
    except Exception as e:
        print("\n❌ ERROR during data preparation:")
        print(e)

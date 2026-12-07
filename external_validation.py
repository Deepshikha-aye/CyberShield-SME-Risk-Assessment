import pandas as pd
import numpy as np
import joblib

# Load Tuesday-trained model
model = joblib.load("bruteforce_model.pkl")

# Load expected features
features = joblib.load("feature_names.pkl")

# Read Wednesday dataset in smaller chunks
file_path = "external_test/Wednesday-workingHours.pcap_ISCX.csv"

total_benign = 0
false_positives = 0
invalid_rows = 0

for chunk in pd.read_csv(file_path, chunksize=100000):

    # Clean column names
    chunk.columns = chunk.columns.str.strip()

    # Select only normal traffic
    chunk["Label"] = chunk["Label"].astype(str).str.strip()
    benign = chunk[chunk["Label"] == "BENIGN"].copy()

    if benign.empty:
        continue

    # Select model features
    X = benign[features].apply(pd.to_numeric, errors="coerce")

    # Remove invalid values
    X = X.replace([np.inf, -np.inf], np.nan)

    valid_rows = X.notna().all(axis=1)

    invalid_rows += (~valid_rows).sum()
    X = X[valid_rows]

    if X.empty:
        continue

    # Predict using Tuesday-trained model
    predictions = model.predict(X)

    total_benign += len(predictions)
    false_positives += (predictions == 1).sum()


print("\nEXTERNAL VALIDATION RESULTS")
print("---------------------------")

print("Benign records tested:", total_benign)
print("False positives:", false_positives)
print("Invalid records skipped:", invalid_rows)

if total_benign > 0:
    false_positive_rate = (
        false_positives / total_benign
    ) * 100

    print(f"False Positive Rate: {false_positive_rate:.4f}%")
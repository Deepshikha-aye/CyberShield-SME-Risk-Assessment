
import pandas as pd
import numpy as np
import joblib

# Load model and feature names
model = joblib.load("bruteforce_model.pkl")
features = joblib.load("feature_names.pkl")

# Load external traffic data
df = pd.read_csv("new_traffic.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Check required features
missing = set(features) - set(df.columns)

if missing:
    raise ValueError(f"Missing features: {missing}")

# Arrange features in training order
X = df[features].apply(pd.to_numeric, errors="coerce")

# Handle invalid values
X = X.replace([np.inf, -np.inf], np.nan)

if X.isna().any().any():
    raise ValueError("Input contains missing or invalid values.")

# Predict
predictions = model.predict(X)
probabilities = model.predict_proba(X)

# Get the model's confidence for each prediction
for i, prediction in enumerate(predictions):

    confidence = probabilities[i][prediction] * 100

    print(f"\nRecord {i + 1}:")

    if prediction == 1:
        print(" BRUTE-FORCE ATTACK DETECTED!")
    else:
        print(" BENIGN TRAFFIC")

    print(f"Prediction Confidence: {confidence:.2f}%")

import pandas as pd

file_path = "dataset/Tuesday-WorkingHours.pcap_ISCX.csv"

df = pd.read_csv(file_path)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove duplicate rows
df = df.drop_duplicates()

# Convert labels into two classes
df["Label"] = df["Label"].apply(
    lambda x: "BENIGN" if x == "BENIGN" else "BRUTE_FORCE"
)

print("Dataset Shape:", df.shape)

print("\nClass Distribution:")
print(df["Label"].value_counts())
df["Label"] = df["Label"].map({
    "BENIGN": 0,
    "BRUTE_FORCE": 1
})

print("\nEncoded Labels:")
print(df["Label"].value_counts())
# Separate features and target
X = df.drop("Label", axis=1)
y = df["Label"]
import numpy as np

# Replace infinity with NaN
X = X.replace([np.inf, -np.inf], np.nan)

# Remove rows containing NaN
valid_rows = X.notna().all(axis=1)

X = X[valid_rows]
y = y[valid_rows]

print("\nAfter removing invalid values:")
print("Features Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

from sklearn.model_selection import train_test_split

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

print("\nTraining Labels:")
print(y_train.value_counts())

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)
from sklearn.ensemble import RandomForestClassifier

# Create the model
model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

# Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed!")

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Make predictions on test data
y_pred = model.predict(X_test)

# Evaluate model
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["BENIGN", "BRUTE_FORCE"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

import joblib
import os

# Save trained model
joblib.dump(model, "bruteforce_model.pkl")

# Save feature names
joblib.dump(X.columns.tolist(), "feature_names.pkl")

print("\nModel and features saved successfully!")
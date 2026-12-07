import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Load saved model
model = joblib.load("bruteforce_model.pkl")

print("Model loaded successfully!")
print("\nModel Type:", type(model).__name__)

print("\nNumber of Features:", model.n_features_in_)
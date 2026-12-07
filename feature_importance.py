import joblib
import pandas as pd

# Load trained model
model = joblib.load("bruteforce_model.pkl")

# Load feature names
features = joblib.load("feature_names.pkl")

# Get feature importance
importance = model.feature_importances_

# Create a table
importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

# Sort from highest to lowest
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 10 Important Features:")
print(importance_df.head(10).to_string(index=False))
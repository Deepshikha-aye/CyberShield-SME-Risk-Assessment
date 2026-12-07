
from sklearn.ensemble import RandomForestClassifier
import joblib
import pandas as pd
from scipy.io import arff

data, metadata = arff.loadarff(
    "ML_Model/dataset/Training Dataset.arff"
)

df = pd.DataFrame(data)
df=df.map(lambda x: int(x.decode()) if isinstance(x,bytes) else x)

print (df.head())
print(df.dtypes)
print(df["Result"].value_counts())
# Separate input features and target

X = df.drop("Result", axis=1)
y = df["Result"]

print("Features:", X.shape)
print("Target:", y.shape)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
joblib.dump(X_test.iloc[0].tolist(), "ML_Model/sample_features.pkl")
print("Sample features saved!")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Create the ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print("Model training completed!")

joblib.dump(X.columns.tolist(), "ML_Model/feature_names.pkl")
print("Feature names saved!")
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy * 100, "%")
joblib.dump(accuracy,"ML_Model/model_accuracy.pkl")

# Detailed evaluation
print(classification_report(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

import joblib

joblib.dump(model, "ML_Model/phishing_model.pkl")

print("Model saved successfully!")
joblib.dump(X.columns.tolist(), "ML_Model/feature_names.pkl")

print("Feature names saved!")
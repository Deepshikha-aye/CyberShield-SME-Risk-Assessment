
import joblib
import pandas as pd

feature_names = joblib.load("ML_Model/feature_names.pkl")

model = joblib.load("ML_Model/phishing_model.pkl")
print("Phishing detection model loaded successfully!")

accuracy=joblib.load("ML_Model/model_accuracy.pkl")
print("Model test accuracy:",round(accuracy * 100,2),"%")

feature_names=joblib.load("ML_Model/feature_names.pkl")


def predict_website(features):
    prediction = model.predict(pd.DataFrame([features],columns =feature_names))
    return prediction[0]

print("\nWebsite Features:")
for i, features in enumerate(feature_names,start=1):
    print(i,features)

choice = input("Enter 1 for saved sample or 2 for new input: ")

if choice == "1":
    website_features = joblib.load("ML_Model/sample_features.pkl")

elif choice == "2":
    website_features = []

    for feature in feature_names:
        while True:
            try:
                value = int(input(f"Enter {feature} (-1, 0, 1): "))

                if value in [-1, 0, 1]:
                    website_features.append(value)
                    break
                else:
                    print("Invalid value! Enter -1, 0, or 1.")
            except ValueError:
                    print("please enter a number")

else:
    print("Invalid choice!")
    exit()
    
input_data = pd.DataFrame([website_features], columns=feature_names)
result = model.predict(input_data)
probability = model.predict_proba(input_data)

confidence = max(probability[0]) * 100

print("Model Confidence:", round(confidence, 2), "%")
if result[0] == -1:
    status = "PHISHING"
    message = "Warning! This website may be malicious."
else:
    status = "LEGITIMATE"
    message = "No phishing indicators detected by the model."

print("\n========== SCAN REPORT ==========")
print("Website Status:", status)
print("Model Confidence:", round(confidence, 2), "%")
print("Result:", message)
print("================================")

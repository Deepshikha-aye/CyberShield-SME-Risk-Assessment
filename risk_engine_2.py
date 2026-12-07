import pandas as pd
import joblib
import os
from scoring_engine import ( create_ml_risk_record, generate_recommendations )
from evidence_module import (
    collect_sme_evidence,
    assess_likelihood,
    assess_impact,
    assess_phishing_threat,
    assess_bruteforce_threat
)
from report_generator import generate_risk_report
# ==========================================
# CYBERSHIELD
# SME CYBERSECURITY RISK ASSESSMENT SYSTEM
# ==========================================


# ==========================================
# LOAD PHISHING ML MODEL
# ==========================================

phishing_model_path = os.path.join(
    "ML_Model",
    "phishing_model.pkl"
)

phishing_model = joblib.load(phishing_model_path)


# ==========================================
# LOAD BRUTE FORCE ML MODEL
# ==========================================

bruteforce_model_path = os.path.join(
    "BruteForce_Model",
    "bruteforce_model.pkl"
)

bruteforce_model = joblib.load(bruteforce_model_path)


print("CyberShield ML models loaded successfully!")

# ==========================================
# LOAD MODEL FEATURES
# ==========================================

phishing_features_path = os.path.join(
    "ML_Model",
    "feature_names.pkl"
)

bruteforce_features_path = os.path.join(
    "BruteForce_Model",
    "feature_names.pkl"
)

phishing_features = joblib.load(phishing_features_path)

bruteforce_features = joblib.load(bruteforce_features_path)

# ==========================================
# GENERIC ML PREDICTION FUNCTION
# ==========================================

def get_prediction(model, features, input_data):

    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    prediction = model.predict(input_df)[0]

    confidence = model.predict_proba(input_df)[0].max()

    return prediction, confidence
def predict_phishing(input_data):
    prediction, confidence = get_prediction(
        phishing_model, phishing_features, input_data
    )

    if prediction == -1:
        result = "PHISHING"
    else:
        result = "LEGITIMATE"

    return {
        "prediction": result,
        "confidence": round(float(confidence * 100), 2)
    }


def predict_bruteforce(input_data):
    prediction, confidence = get_prediction(
        bruteforce_model, bruteforce_features, input_data
    )

    if prediction == 1:
        result = "BRUTE_FORCE"
    else:
        result = "BENIGN"

    return {
        "prediction": result,
        "confidence": round(float(confidence * 100), 2)
    }



print("\nPhishing model features:", len(phishing_features))
print("Brute-force model features:", len(bruteforce_features))

# ==========================================
# LOAD SAMPLE INPUTS
# ==========================================

phishing_sample_path = os.path.join(
    "ML_Model",
    "sample_features.pkl"
)

phishing_sample = joblib.load(phishing_sample_path)

bruteforce_sample_path = os.path.join(
    "BruteForce_Model",
    "new_traffic.csv"
)

bruteforce_sample = pd.read_csv(bruteforce_sample_path)

print("\nSample inputs loaded successfully!")
print("\nPhishing sample:")
print(type(phishing_sample))

print("\nBrute-force sample:")
print(bruteforce_sample.shape)
print(bruteforce_sample.head(1))

print("\n--- BRUTE-FORCE MODEL TEST ---")

for i in range(len(bruteforce_sample)):

    traffic_input = bruteforce_sample.iloc[i].to_dict()

    result = predict_bruteforce(traffic_input)

    print(f"\nTraffic Record {i + 1}:")
    print(result)


print("\n===== CYBERSHIELD SME EVIDENCE =====")

sme_evidence = collect_sme_evidence()

print("\nSME evidence collected successfully!")
# ==========================================
# BRUTE-FORCE RISK ASSESSMENT
# ==========================================

print("\n--- BRUTE-FORCE RISK ASSESSMENT ---")

for i in range(len(bruteforce_sample)):

    traffic_input = bruteforce_sample.iloc[i].to_dict()

    bruteforce_result = predict_bruteforce(traffic_input)

    if bruteforce_result["prediction"] == "BRUTE_FORCE":

        print("\nBrute-force attack detected by ML!")

        brute_evidence = assess_bruteforce_threat()

        bruteforce_likelihood = assess_likelihood(
            brute_evidence,
            "BRUTE_FORCE"
        )

        bruteforce_impact = assess_impact(sme_evidence)

        bruteforce_risk = create_ml_risk_record(
            risk_id=f"R00{i + 2}",
            ml_result=bruteforce_result,
            affected_asset="SME network and authentication services",
            likelihood=bruteforce_likelihood,
            impact=bruteforce_impact
        )

        print(bruteforce_risk)

    else:
        print(f"Traffic Record {i + 1}: No brute-force threat detected.")

# ==========================================
# PHISHING RISK ASSESSMENT
# ==========================================

print("\n--- PHISHING RISK ASSESSMENT ---")

phishing_result = predict_phishing(phishing_sample)

if phishing_result["prediction"] == "PHISHING":

    print("\nPhishing attack detected by ML!")

    phishing_evidence = assess_phishing_threat()

    phishing_likelihood = assess_likelihood(
        phishing_evidence,
        "PHISHING"
    )

    phishing_impact = assess_impact(sme_evidence)

    phishing_risk = create_ml_risk_record(
        risk_id="R001",
        ml_result=phishing_result,
        affected_asset="Employee email accounts",
        likelihood=phishing_likelihood,
        impact=phishing_impact
    )

    print(phishing_risk)

else:
    print("No phishing threat detected.")

# ==========================================
# CYBERSHIELD RISK PRIORITIZATION
# ==========================================

print("\n===== RISK PRIORITIZATION =====")

risk_register = []

if "bruteforce_risk" in locals():
    risk_register.append(bruteforce_risk)

if "phishing_risk" in locals():
    risk_register.append(phishing_risk)

risk_register.sort(
    key=lambda risk: risk["Risk Score"],
    reverse=True
)

for rank, risk in enumerate(risk_register, start=1):

    print(f"\nPriority Rank: {rank}")
    print(f"Risk ID: {risk['Risk ID']}")
    print(f"Threat: {risk['Threat']}")
    print(f"Risk Score: {risk['Risk Score']}/25")
    print(f"Risk Level: {risk['Risk Level']}")

    print("\nRecommended Security Measures:")

    risk["Recommendations"]=generate_recommendations(risk["Threat"])

    for recommendation in risk["Recommendations"]:
        print(f"- {recommendation}")

generate_risk_report(sme_evidence,risk_register)

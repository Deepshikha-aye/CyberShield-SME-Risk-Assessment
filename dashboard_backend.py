import os
import pandas as pd
import joblib

from scoring_engine import (
    create_ml_risk_record,
    generate_recommendations
)
from evidence_module import (
    assess_likelihood,
    assess_impact
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load phishing model
phishing_model = joblib.load(
    os.path.join(BASE_DIR, "ML_Model", "phishing_model.pkl")
)

phishing_features = joblib.load(
    os.path.join(BASE_DIR, "ML_Model", "feature_names.pkl")
)

phishing_sample = joblib.load(
    os.path.join(BASE_DIR, "ML_Model", "sample_features.pkl")
)

# Load brute force model
bruteforce_model = joblib.load(
    os.path.join(BASE_DIR, "BruteForce_Model", "bruteforce_model.pkl")
)

bruteforce_features = joblib.load(
    os.path.join(BASE_DIR, "BruteForce_Model", "feature_names.pkl")
)

bruteforce_sample = pd.read_csv(
    os.path.join(BASE_DIR, "BruteForce_Model", "new_traffic.csv")
)


# Generic prediction function
def get_prediction(model, features, input_data):

    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    prediction = model.predict(input_df)[0]

    confidence = model.predict_proba(input_df)[0].max()

    return prediction, confidence


# Phishing prediction
def predict_phishing(input_data):

    prediction, confidence = get_prediction(
        phishing_model,
        phishing_features,
        input_data
    )

    if prediction == -1:
        result = "PHISHING"
    else:
        result = "LEGITIMATE"

    return {
        "prediction": result,
        "confidence": round(float(confidence * 100), 2)
    }


# Brute force prediction
def predict_bruteforce(input_data):

    prediction, confidence = get_prediction(
        bruteforce_model,
        bruteforce_features,
        input_data
    )

    if prediction == 1:
        result = "BRUTE_FORCE"
    else:
        result = "BENIGN"

    return {
        "prediction": result,
        "confidence": round(float(confidence * 100), 2)
    }

def assess_detected_threat(
    threat_result,
    risk_id,
    affected_asset,
    sme_evidence,
    threat_evidence,
    threat
):

    if threat_result["prediction"] in ["BENIGN", "LEGITIMATE"]:
        return None

    likelihood = assess_likelihood(
        threat_evidence,
        threat
    )

    impact = assess_impact(sme_evidence)

    risk_record = create_ml_risk_record(
        risk_id=risk_id,
        ml_result=threat_result,
        affected_asset=affected_asset,
        likelihood=likelihood,
        impact=impact
    )

    if risk_record:
        risk_record["Recommendations"] = generate_recommendations(
            risk_record["Threat"]
        )

    return risk_record
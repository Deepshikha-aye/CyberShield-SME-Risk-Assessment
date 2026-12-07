def create_risk_record(
    risk_id,
    threat,
    affected_asset,
    likelihood,
    impact,
    evidence,
    nist_function
):
    risk_record = {
        "Risk ID": risk_id,
        "Threat": threat,
        "Affected Asset": affected_asset,
        "Likelihood": likelihood,
        "Impact": impact,
        "Evidence": evidence,
        "NIST Function": nist_function
    }

    return risk_record


# ==========================================
# NUMERICAL RISK SCORING
# ==========================================

def calculate_risk_score(likelihood, impact):

    risk_values = {
        "Very Low": 1,
        "Low": 2,
        "Moderate": 3,
        "High": 4,
        "Very High": 5
    }

    likelihood_score = risk_values[likelihood]
    impact_score = risk_values[impact]

    risk_score = likelihood_score * impact_score

    return risk_score


# ==========================================
# CATEGORICAL RISK ASSESSMENT
# ==========================================

def assess_risk(likelihood, impact):

    risk_matrix = {
        "Very High": {
            "Very Low": "Very Low",
            "Low": "Low",
            "Moderate": "Moderate",
            "High": "High",
            "Very High": "Very High"
        },
        "High": {
            "Very Low": "Very Low",
            "Low": "Low",
            "Moderate": "Moderate",
            "High": "High",
            "Very High": "Very High"
        },
        "Moderate": {
            "Very Low": "Very Low",
            "Low": "Low",
            "Moderate": "Moderate",
            "High": "Moderate",
            "Very High": "High"
        },
        "Low": {
            "Very Low": "Very Low",
            "Low": "Very Low",
            "Moderate": "Low",
            "High": "Low",
            "Very High": "Moderate"
        },
        "Very Low": {
            "Very Low": "Very Low",
            "Low": "Very Low",
            "Moderate": "Very Low",
            "High": "Low",
            "Very High": "Low"
        }
    }

    return risk_matrix[likelihood][impact]

def get_nist_mapping(threat):

    nist_mapping = {

        "PHISHING": {
            "Govern (GV)": [
                ("GV.PO", "Policy")
            ],
            "Identify (ID)": [
                ("ID.AM", "Asset Management"),
                ("ID.RA", "Risk Assessment")
            ],
            "Protect (PR)": [
                ("PR.AT", "Awareness and Training"),
                ("PR.AA", "Identity Management, Authentication and Access Control"),
                ("PR.DS", "Data Security")
            ],
            "Detect (DE)": [
                ("DE.CM", "Continuous Monitoring")
            ],
            "Respond (RS)": [
                ("RS.MA", "Incident Management")
            ],
            "Recover (RC)": [
                ("RC.RP", "Incident Recovery Plan Execution")
            ]
        },

        "BRUTE_FORCE": {
            "Govern (GV)": [
                ("GV.PO", "Policy")
            ],
            "Identify (ID)": [
                ("ID.AM", "Asset Management"),
                ("ID.RA", "Risk Assessment")
            ],
            "Protect (PR)": [
                ("PR.AA", "Identity Management, Authentication and Access Control"),
                ("PR.DS", "Data Security")
            ],
            "Detect (DE)": [
                ("DE.CM", "Continuous Monitoring")
            ],
            "Respond (RS)": [
                ("RS.MA", "Incident Management")
            ],
            "Recover (RC)": [
                ("RC.RP", "Incident Recovery Plan Execution")
            ]
        }
    }

    return nist_mapping.get(threat.upper(), {})

# ==========================================
# ML-BASED RISK RECORD
# ==========================================

def create_ml_risk_record(
    risk_id,
    ml_result,
    affected_asset,
    likelihood,
    impact
):

    threat = ml_result["prediction"]
    confidence = ml_result["confidence"]

    if threat in ("LEGITIMATE", "BENIGN"):
        return None

    evidence = (
        f"ML model detected {threat} "
        f"with {confidence}% confidence"
    )

    risk_level = assess_risk(likelihood, impact)

    risk_score = calculate_risk_score(
        likelihood,
        impact
    )

# Get NIST CSF 2.0 mapping
    nist_mapping = get_nist_mapping(threat)

    nist_functions = ", ".join(nist_mapping.keys())

    risk_record = create_risk_record(
        risk_id=risk_id,
        threat=threat,
        affected_asset=affected_asset,
        likelihood=likelihood,
        impact=impact,
        evidence=evidence,
        nist_function=nist_functions
)

    risk_record["Risk Score"] = risk_score
    risk_record["Risk Level"] = risk_level
    risk_record["NIST Mapping"] = nist_mapping

    return risk_record

# ==========================================
# SECURITY RECOMMENDATION ENGINE
# ==========================================

def generate_recommendations(threat):

    recommendations = {
        "BRUTE_FORCE": [
            "Enable Multi-Factor Authentication (MFA).",
            "Implement account lockout after repeated failed login attempts.",
            "Monitor authentication logs for suspicious login activity.",
            "Restrict administrator account access.",
            "Use strong and unique passwords."
        ],

        "PHISHING": [
            "Implement email filtering and anti-phishing protection.",
            "Conduct regular employee phishing awareness training.",
            "Enable Multi-Factor Authentication (MFA).",
            "Avoid clicking suspicious links or attachments.",
            "Implement email authentication protocols such as SPF, DKIM, and DMARC."
        ]
    }

    return recommendations.get(
        threat,
        ["No specific recommendations available."]
    )
def generate_recommendations(threat):

    recommendations = {
        "BRUTE_FORCE": [
            "Enable Multi-Factor Authentication (MFA).",
            "Implement account lockout after repeated failed login attempts.",
            "Monitor authentication logs for suspicious login activity.",
            "Restrict administrator account access.",
            "Use strong and unique passwords."
        ],

        "PHISHING": [
            "Implement email filtering and anti-phishing protection.",
            "Conduct regular employee phishing awareness training.",
            "Enable Multi-Factor Authentication (MFA).",
            "Avoid clicking suspicious links or attachments.",
            "Implement email authentication protocols such as SPF, DKIM, and DMARC."
        ]
    }

    return recommendations.get(
        threat,
        ["No specific recommendations available."]
    )

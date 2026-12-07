import streamlit as st
import pandas as pd
from report_generator import generate_risk_report

from dashboard_backend import (
predict_phishing,
predict_bruteforce,
phishing_sample,
bruteforce_sample,
assess_detected_threat
)

st.set_page_config(
page_title="CyberShield",
page_icon="🛡️",
layout="wide"
)

st.title("🛡️ CyberShield")
st.subheader("SME Cybersecurity Risk Assessment & Management System")

st.markdown("---")

#SME Information

st.header("🏢 Business Information")

business_name = st.text_input("Business Name")

industry = st.selectbox(
"Industry",
["IT", "Healthcare", "Finance", "Education", "Manufacturing", "Retail", "Other"]
)

asset_criticality = st.selectbox(
"Asset Criticality",
["Low", "Moderate", "High"]
)

sme_evidence = {
"Business Name": business_name,
"Business Industry": industry,
"Asset Criticality": asset_criticality
}

st.markdown("---")

#Phishing Evidence

st.header("🎣 Phishing Evidence")

clicked_link = st.selectbox(
"Did an employee click the suspicious phishing link?",
["No", "Yes"]
)

credentials_entered = st.selectbox(
"Were login credentials entered on the suspicious website?",
["No", "Yes"]
)

email_filtering = st.selectbox(
"Does the business use email filtering?",
["No", "Yes"]
)

employee_training = st.selectbox(
"Do employees receive phishing awareness training?",
["No", "Yes"]
)

previous_phishing = st.selectbox(
"Has the business experienced phishing incidents before?",
["No", "Yes"]
)

phishing_evidence = {
"Clicked Link": clicked_link,
"Credentials Entered": credentials_entered,
"Email Filtering": email_filtering,
"Employee Training": employee_training,
"Previous Incidents": previous_phishing
}

st.markdown("---")

#Brute Force Evidence

st.header("🔐 Brute Force Evidence")

successful_login = st.selectbox(
"Was a login successful during the brute-force attack?",
["No", "Yes"]
)

admin_account = st.selectbox(
"Was the targeted account an administrator account?",
["No", "Yes"]
)

mfa_enabled = st.selectbox(
"Is multi-factor authentication (MFA) enabled?",
["No", "Yes"]
)

login_restrictions = st.selectbox(
"Are repeated failed login attempts restricted?",
["No", "Yes"]
)

previous_bruteforce = st.selectbox(
"Has the business experienced unauthorized login attempts before?",
["No", "Yes"]
)

bruteforce_evidence = {
"Successful Login": successful_login,
"Admin Account": admin_account,
"MFA Enabled": mfa_enabled,
"Login Restrictions": login_restrictions,
"Previous Incidents": previous_bruteforce
}

st.markdown("---")

#Run Assessment

# Run Assessment

if st.button("🚀 Run CyberShield Risk Assessment", type="primary"):

    if not business_name.strip():
        st.warning("Please enter the business name.")

    else:

        phishing_result = predict_phishing(phishing_sample)

        bruteforce_result = predict_bruteforce(
            bruteforce_sample.iloc[1].to_dict()
        )

        st.write("Phishing Prediction:", phishing_result)
        st.write("Brute-Force Prediction:", bruteforce_result)

        phishing_risk = assess_detected_threat(
            phishing_result,
            "R001",
            "Employee email accounts",
            sme_evidence,
            phishing_evidence,
            "PHISHING"
        )

        bruteforce_risk = assess_detected_threat(
            bruteforce_result,
            "R002",
            "SME network and authentication services",
            sme_evidence,
            bruteforce_evidence,
            "BRUTE_FORCE"
        )

        risk_register = []

        if phishing_risk:
            risk_register.append(phishing_risk)

        if bruteforce_risk:
            risk_register.append(bruteforce_risk)

        risk_register.sort(
            key=lambda risk: risk["Risk Score"],
            reverse=True
        )

        st.session_state["risk_register"] = risk_register
        st.session_state["sme_evidence"] = sme_evidence

        st.success("CyberShield Assessment Completed!")
#Display Results

risk_register=st.session_state.get("risk_register",[])

if "risk_register" in st.session_state:

    st.header("📊 Risk Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Risks", len(risk_register))

high_risks = sum(
    1 for risk in risk_register
    if risk["Risk Level"] == "High"
)

col2.metric("High Risks", high_risks)

col3.metric(
    "Business",
    st.session_state.get("sme_evidence",{}).get("Business Name","Not assessed")
)

st.header("📋 Risk Register")

if risk_register:

    df = pd.DataFrame([
        {
            "Risk ID": risk["Risk ID"],
            "Threat": risk["Threat"],
            "Likelihood": risk["Likelihood"],
            "Impact": risk["Impact"],
            "Risk Score": risk["Risk Score"],
            "Risk Level": risk["Risk Level"]
        }
        for risk in risk_register
    ])

    st.dataframe(df, use_container_width=True)

    for risk in risk_register:

        with st.expander(
            f"{risk['Threat']} — {risk['Risk Level']} Risk"
        ):

            st.write("Affected Asset:", risk["Affected Asset"])

            st.write("Evidence:", risk["Evidence"])

            st.write("NIST Functions:", risk["NIST Function"])

            st.subheader("Recommendations")

            for recommendation in risk["Recommendations"]:
                st.write("•", recommendation)

else:
    st.info("No threats were detected by the ML models.")


st.markdown("---")

st.header("📄 Download Risk Assessment Report")

if st.button("Generate PDF Report"):

    generate_risk_report(
        st.session_state["sme_evidence"],
        st.session_state["risk_register"]
        )
    
    st.write("DEBUG-Risk Register:",risk_register)
        

    report_path = "CyberShield_Risk_Assessment_Report.pdf"

    with open(report_path, "rb") as pdf_file:

        st.download_button(
        label="⬇️ Download PDF",
        data=pdf_file,
        file_name="CyberShield_Risk_Assessment_Report.pdf",
        mime="application/pdf"
            )
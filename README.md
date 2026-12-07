# CyberShield-SME-Risk-Assessment
ML based cybersecurity risk assessment system for SMEs using phishing and brute-force detection,risk scoring,and NIST CSF mapping.
CyberShield – SME Cybersecurity Risk Assessment System

CyberShield is a machine-learning-based cybersecurity risk assessment system designed to help Small and Medium Enterprises (SMEs) identify potential cyber threats and understand their security risks.

The system integrates machine learning models with an evidence-based risk assessment approach to generate risk scores, classify threats, and recommend appropriate security measures.

Key Features

- Phishing Detection: Identifies potentially phishing websites using a Random Forest machine learning model.
- Brute-Force Detection: Detects brute-force login traffic using a machine learning model.
- SME Risk Assessment: Evaluates cybersecurity risks using likelihood and impact.
- Risk Register: Displays detected threats, risk scores, and risk levels.
- NIST CSF Mapping: Maps identified risks to relevant NIST Cybersecurity Framework functions.
- Security Recommendations: Provides recommendations based on identified threats.
- PDF Report Generation: Generates downloadable cybersecurity risk assessment reports.

Technologies Used

- Python
- Machine Learning
- Scikit-learn
- Pandas
- Streamlit
- ReportLab
- NIST Cybersecurity Framework



How to Run

1. Clone the repository:

git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

cd CyberShield-SME-Risk-Assessment

3. Install the required dependencies:

pip install streamlit pandas scikit-learn reportlab

4. Run the application:

python -m streamlit run app.py

Project Objective

The objective of CyberShield is to make cybersecurity risk assessment more accessible to SMEs by combining machine learning-based threat detection with structured risk evaluation and actionable security recommendations.

Developed By

CyberShield – Academic Mini Project

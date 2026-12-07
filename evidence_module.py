def collect_sme_evidence():

    print("\n===== CYBERSHIELD SME ASSESSMENT =====")

    business_name = input("Enter SME/business name: ")

    print("\n--- BUSINESS INFORMATION ---")

    business_type = input("Enter business industry: ")

    while True:
        asset_criticality = input(
            "How important are the affected systems to the business? (Low/Moderate/High): "
        ).strip().title()

        if asset_criticality in ["Low", "Moderate", "High"]:
            break
        else:
            print("Invalid input! Please enter Low, Moderate, or High.")

    evidence = {
        "Business Name": business_name,
        "Business Industry": business_type,
        "Asset Criticality": asset_criticality
    }

    return evidence


def get_yes_no(question):
    while True:
        answer = input(question).strip().lower()

        if answer == "yes":
            return "Yes"
        elif answer == "no":
            return "No"
        else:
            print("Invalid input! Please enter Yes or No.")


def assess_phishing_threat():

    print("\n--- PHISHING THREAT ASSESSMENT ---")

    clicked_link = get_yes_no(
        "Did an employee click the suspicious phishing link? (Yes/No): "
    )

    credentials_entered = get_yes_no(
        "Did an employee enter login credentials on the suspicious website? (Yes/No): "
    )

    email_filtering = get_yes_no(
        "Does the business use email filtering? (Yes/No): "
    )

    employee_training = get_yes_no(
        "Do employees receive phishing awareness training? (Yes/No): "
    )

    previous_incidents = get_yes_no(
        "Has the business experienced phishing incidents before? (Yes/No): "
    )

    evidence = {
        "Clicked Link": clicked_link,
        "Credentials Entered": credentials_entered,
        "Email Filtering": email_filtering,
        "Employee Training": employee_training,
        "Previous Incidents": previous_incidents
    }

    return evidence


def assess_bruteforce_threat():

    print("\n--- BRUTE-FORCE THREAT ASSESSMENT ---")

    successful_login = get_yes_no(
        "Was a login successful during the brute-force attack? (Yes/No): "
    )

    admin_account = get_yes_no(
        "Was the targeted account an administrator account? (Yes/No): "
    )

    mfa_enabled = get_yes_no(
        "Is multi-factor authentication (MFA) enabled? (Yes/No): "
    )

    login_restrictions = get_yes_no(
        "Are repeated failed login attempts restricted? (Yes/No): "
    )

    previous_incidents = get_yes_no(
        "Has the business experienced unauthorized login attempts before? (Yes/No): "
    )

    evidence = {
        "Successful Login": successful_login,
        "Admin Account": admin_account,
        "MFA Enabled": mfa_enabled,
        "Login Restrictions": login_restrictions,
        "Previous Incidents": previous_incidents
    }

    return evidence


def assess_likelihood(evidence, threat):

    if threat == "PHISHING":

        if evidence["Credentials Entered"] == "Yes":
            likelihood = "High"

        elif evidence["Clicked Link"] == "Yes":
            likelihood = "High"

        elif evidence["Previous Incidents"] == "Yes":
            likelihood = "High"

        elif evidence["Email Filtering"] == "Yes" and evidence["Employee Training"] == "Yes":
            likelihood = "Low"

        else:
            likelihood = "Moderate"

    elif threat == "BRUTE_FORCE":

        if evidence["Successful Login"] == "Yes":
            likelihood = "High"

        elif evidence["Previous Incidents"] == "Yes":
            likelihood = "High"

        elif evidence["MFA Enabled"] == "Yes" and evidence["Login Restrictions"] == "Yes":
            likelihood = "Low"

        else:
            likelihood = "Moderate"

    else:
        likelihood = "Unknown"

    return likelihood


def assess_impact(evidence):

    asset_criticality = evidence["Asset Criticality"]

    if asset_criticality == "High":
        impact = "High"

    elif asset_criticality == "Moderate":
        impact = "Moderate"

    elif asset_criticality == "Low":
        impact = "Low"

    else:
        impact = "Unknown"

    return impact
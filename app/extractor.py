import re


FRAUD_KEYWORDS = [
    "fraud",
    "inconsistent",
    "staged"
]


MANDATORY_FIELDS = [
    "policyNumber",
    "incidentDate",
    "claimType",
    "estimatedDamage"
]



def extract_fields(text: str):
    fields = {
        "policyNumber": None,
        "policyholderName": None,
        "effectiveDates": None,
        "incidentDate": None,
        "incidentTime": None,
        "incidentLocation": None,
        "incidentDescription": None,
        "claimant": None,
        "thirdParties": [],
        "contactDetails": None,
        "assetType": None,
        "assetId": None,
        "estimatedDamage": None,
        "claimType": None,
        "attachments": [],
        "initialEstimate": None
    }

    policy_match = re.search(r"POLICY NUMBER[:\s]+([A-Z0-9-]+)", text, re.IGNORECASE)
    if policy_match:
        fields["policyNumber"] = policy_match.group(1)

    incident_date_match = re.search(
        r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})",
        text,
        re.IGNORECASE
    )

    if incident_date_match:
        fields["incidentDate"] = incident_date_match.group(1)

    estimate_match = re.search(
        r"ESTIMATE AMOUNT[:\s]+\$?([\d,]+)",
        text,
        re.IGNORECASE
    )

    if estimate_match:
        amount = estimate_match.group(1).replace(",", "")
        fields["estimatedDamage"] = int(amount)
        fields["initialEstimate"] = int(amount)

    description_match = re.search(
        r"DESCRIPTION OF ACCIDENT:\s*([\s\S]*?)\s*ESTIMATE AMOUNT",
        text,
        re.IGNORECASE
    )

    if description_match:
        fields["incidentDescription"] = description_match.group(1).strip()

    if "injury" in text.lower():
        fields["claimType"] = "injury"
    elif "vehicle" in text.lower():
        fields["claimType"] = "vehicle"
    else:
        fields["claimType"] = "unknown"

    if "V.I.N" in text or "VEH #" in text:
        fields["assetType"] = "Automobile"

    vin_match = re.search(r"V\.I\.N\.?[:\s]+([A-Z0-9]+)", text)
    if vin_match:
        fields["assetId"] = vin_match.group(1)

    fraud_detected = False

    for keyword in FRAUD_KEYWORDS:
        if keyword.lower() in text.lower():
            fraud_detected = True
            break

    return fields, fraud_detected

MANDATORY_FIELDS = [
    "policyNumber",
    "incidentDate",
    "claimType",
    "estimatedDamage"
]



def validate_fields(fields):
    missing_fields = []

    for field in MANDATORY_FIELDS:
        value = fields.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    return missing_fields

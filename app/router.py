def determine_route(fields, missing_fields, fraud_detected):
    reasoning = ""

    if missing_fields:
        reasoning = (
            "Claim routed to Manual Review because mandatory "
            "fields are missing."
        )

        return "Manual Review", reasoning

    if fraud_detected:
        reasoning = (
            "Claim routed to Investigation Flag because "
            "fraud-related keywords were detected."
        )

        return "Investigation Flag", reasoning

    if fields.get("claimType") == "injury":
        reasoning = (
            "Claim routed to Specialist Queue because "
            "claim type is injury."
        )

        return "Specialist Queue", reasoning

    estimated_damage = fields.get("estimatedDamage")

    if estimated_damage and estimated_damage < 25000:
        reasoning = (
            "Claim routed to Fast-track because estimated "
            "damage is below ₹25,000."
        )

        return "Fast-track", reasoning

    reasoning = "Claim routed to Manual Review by default."

    return "Manual Review", reasoning

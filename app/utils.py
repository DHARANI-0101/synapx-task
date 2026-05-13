import re



def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()



def normalize_currency(value):
    if value is None:
        return None

    value = str(value).replace(",", "").replace("$", "").strip()

    try:
        return int(float(value))
    except Exception:
        return None



def contains_fraud_keywords(text: str):
    keywords = [
        "fraud",
        "inconsistent",
        "staged"
    ]

    text_lower = text.lower()

    for keyword in keywords:
        if keyword in text_lower:
            return True

    return False
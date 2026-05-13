# Autonomous Insurance Claims Processing Agent

## Overview

This project implements an autonomous insurance claims processing agent for FNOL (First Notice of Loss) documents.

The system:

- Extracts structured insurance claim information
- Detects missing mandatory fields
- Applies business routing rules
- Flags suspicious claims
- Returns structured JSON responses

The solution supports PDF and TXT document processing through a FastAPI backend.

---

# Features

- PDF/TXT FNOL ingestion
- Intelligent field extraction
- Missing field validation
- Fraud keyword detection
- Rule-based routing engine
- JSON response generation
- REST API using FastAPI
- Modular enterprise-style architecture

---

# Routing Rules

| Condition                       | Route              |
| ------------------------------- | ------------------ |
| Estimated damage < ₹25,000      | Fast-track         |
| Missing mandatory fields        | Manual Review      |
| Fraud-related keywords detected | Investigation Flag |
| Claim type = injury             | Specialist Queue   |

Fraud keywords:

- fraud
- inconsistent
- staged

---

# Tech Stack

- Python 3
- FastAPI
- pdfplumber
- Pydantic
- Regex-based extraction
- Uvicorn

---

# Architecture

The system follows a modular pipeline architecture:

1. Document Parsing Layer
2. Extraction Engine
3. Validation Engine
4. Routing Engine
5. JSON Response Generator

---

# Project Structure

```bash
synapx-task/
│
├── app/
│   ├── main.py
│   ├── parser.py
│   ├── extractor.py
│   ├── validator.py
│   ├── router.py
│   ├── utils.py
│   └── models.py
│
├── samples/
├── output/
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repo-url>
cd insurance-claims-processing-agent
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\\Scripts\\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Application

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# API Endpoint

## POST `/process-claim`

Upload:

- PDF
- TXT

Returns:

- extracted fields
- missing fields
- recommended route
- reasoning

---

# Example Response

```json
{
  "extractedFields": {
    "policyNumber": "POL12345",
    "incidentDate": "05/10/2026",
    "incidentDescription": "Minor bumper damage in parking area.",
    "estimatedDamage": 18000,
    "claimType": "vehicle"
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Claim routed to Fast-track because estimated damage is below ₹25,000."
}
```

---

# Test Scenarios

| File              | Expected Route     |
| ----------------- | ------------------ |
| fast_track.txt    | Fast-track         |
| fraud_case.txt    | Investigation Flag |
| injury_claim.txt  | Specialist Queue   |
| manual_review.txt | Manual Review      |

---

# Author

Dharani

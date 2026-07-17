# Resume Analyzer AI

An AI-powered Resume Analyzer that compares a candidate's resume against a Job Description (JD) to evaluate technical fit. The application uses Large Language Models (LLMs) to extract structured information from both documents, performs deterministic skill comparison, and generates an AI-powered hiring verdict.

---

# Features

## Assignment 1 – Skill Gap Checker

The application compares a candidate's resume with a Job Description and provides:

* ✅ Matching Skills
* ✅ Missing Skills
* ✅ Match Percentage

The application uses AI to extract structured information from both the resume and the job description before performing the comparison.

### Workflow

1. Upload Resume (PDF)
2. Enter Job Description
3. AI extracts structured information from both documents.
4. Backend compares the required skills from the Job Description with the candidate's skills.
5. The application displays:

   * Matching Skills
   * Missing Skills
   * Percentage Match

---

## Assignment 2 – Fit Verdict

The application uses AI to determine the overall suitability of a candidate for a role.

It provides:

* ✅ Qualified
* ✅ Almost There
* ✅ Not Yet

along with exactly **three concise reasons** supporting the verdict.

Unlike the skill comparison, the verdict is generated using AI by considering multiple factors including:

* Required Skills
* Preferred Skills
* Experience
* Education
* Certifications
* Projects
* Responsibilities
* Overall candidate profile

---

# Tech Stack

## Backend

* Python
* FastAPI
* LangChain
* Google Gemini
* Pydantic
* PyMuPDF

## Frontend

* React
* JavaScript
* Tailwind CSS
* Axios

---

# Project Architecture

```text
Frontend (React)
        │
        ▼
FastAPI Backend
        │
        ▼
Resume Parser
(PyMuPDF)
        │
        ▼
Analysis Agent (LLM)
        │
        ▼
Structured Output
├── ResumeSchema
└── JobDescriptionSchema
        │
        ▼
Comparison Service
        │
        ▼
Comparison Result
├── Matching Skills
├── Missing Skills
└── Match Percentage
        │
        ▼
Verdict Agent (LLM)
        │
        ▼
Verdict
├── Qualified
├── Almost There
└── Not Yet
```

---

# Backend Workflow

## Step 1 — Resume Parsing

The uploaded PDF resume is parsed into plain text using PyMuPDF.

---

## Step 2 — AI Analysis

A single LangChain agent receives:

* Resume Text
* Job Description

and extracts structured information in a single LLM call.

### Resume Extraction

* Candidate Name
* Skills
* Experience
* Education
* Certifications
* Projects

### Job Description Extraction

* Job Title
* Company
* Required Skills
* Preferred Skills
* Responsibilities
* Qualifications
* Experience Required
* Summary

---

## Step 3 — Skill Comparison

A deterministic comparison service compares the candidate's skills against the required skills extracted from the Job Description.

Outputs:

* Matching Skills
* Missing Skills
* Match Percentage

The match percentage is calculated as:

```
Matching Required Skills
------------------------ × 100
Total Required Skills
```

---

## Step 4 — AI Verdict

A dedicated Verdict Agent receives:

* Structured Resume
* Structured Job Description
* Skill Comparison Result

and determines whether the candidate is:

* Qualified
* Almost There
* Not Yet

along with three concise supporting reasons.

---

# Frontend Features

* Resume Upload
* Job Description Input
* Loading Indicator
* Match Percentage Card
* Matching Skills Panel
* Missing Skills Panel
* AI Verdict Card
* Responsive Dashboard Layout

---

# API

## POST `/analyze`

### Request

* Resume (PDF)
* Job Description (Text)

### Response

```json
{
  "matching_skills": [
    "Python",
    "FastAPI",
    "Docker"
  ],
  "missing_skills": [
    "AWS",
    "Kubernetes"
  ],
  "percentage_match": 60.0,
  "verdict": "Almost There",
  "reasons": [
    "Strong experience with Python and FastAPI.",
    "Meets most required backend technologies.",
    "Missing experience with AWS and Kubernetes."
  ]
}
```

---

# Project Structure

```text
resume_analyser/
│
├── app/
│   ├── agent/
│   │   ├── analysis_agent.py
│   │   └── verdict_agent.py
│   │
│   ├── prompts/
│   │   ├── analysis_prompt.py
│   │   └── verdict_prompt.py
│   │
│   ├── schemas/
│   │   ├── analysis_schema.py
│   │   ├── comparison_schema.py
│   │   ├── jd_schema.py
│   │   ├── resume_schema.py
│   │   └── verdict_schema.py
│   │
│   ├── services/
│   │   ├── comparison_service.py
│   │   ├── llm_service.py
│   │   └── parser_service.py
│   │
│   ├── api/
│   └── core/
│
├── frontend/
│
└── README.md
```

---

# Setup Instructions

## Clone the Repository

```bash
git clone <repository-url>
cd resume_analyser
```

---

## Backend Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
MODEL_NAME=gemini-2.5-flash-lite
```

Run the backend:

```bash
uvicorn app.main:app --reload
```

---

## Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

---

# Design Decisions

* A single Analysis Agent is used to extract structured information from both the resume and the job description in one LLM call, reducing API usage.
* Skill comparison is implemented as deterministic business logic rather than relying on the LLM to ensure consistent and reproducible results.
* A separate Verdict Agent is responsible for generating the hiring verdict and supporting reasons using structured data from the analysis and comparison stages.
* The backend follows a modular architecture with clear separation between AI-powered agents, business logic services, prompts, and schemas.

---

# Future Improvements

* Resume improvement recommendations
* Skill normalization and synonym mapping
* Support for DOCX resumes
* ATS compatibility score
* Candidate ranking across multiple resumes
* Batch resume analysis
* Authentication and analysis history

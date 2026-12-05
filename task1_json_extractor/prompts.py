"""
Parameterized prompt templates with few-shot examples for structured JSON extraction.
"""
import json

# Few-shot example for Invoice extraction
FEW_SHOT_INVOICE_INPUT = """
INVOICE
Apex Cloud Solutions Inc.
100 Innovation Way, Suite 400, Austin, TX 78701
Billing To: Globex Corporation, 55 Wall St, New York, NY
Invoice #: ACS-2024-8841
Date: October 15, 2024
Due: November 15, 2024
Terms: Net 30

Description                       Qty   Unit Price    Total
------------------------------------------------------------
Dedicated Cloud Hosting (Monthly)   2      450.00     900.00
SSL Wildcard Certificate            1      150.00     150.00
Database Migration Consulting       5      120.00     600.00

Subtotal:                                            1650.00
State Sales Tax (8.25%):                              136.13
Total Amount Due:                                   $1786.13 USD
"""

FEW_SHOT_INVOICE_OUTPUT = {
    "document_type": "invoice",
    "invoice_number": "ACS-2024-8841",
    "invoice_date": "2024-10-15",
    "due_date": "2024-11-15",
    "vendor_name": "Apex Cloud Solutions Inc.",
    "vendor_address": "100 Innovation Way, Suite 400, Austin, TX 78701",
    "customer_name": "Globex Corporation",
    "customer_address": "55 Wall St, New York, NY",
    "currency": "USD",
    "line_items": [
        {
            "description": "Dedicated Cloud Hosting (Monthly)",
            "quantity": 2.0,
            "unit_price": 450.0,
            "total_price": 900.0
        },
        {
            "description": "SSL Wildcard Certificate",
            "quantity": 1.0,
            "unit_price": 150.0,
            "total_price": 150.0
        },
        {
            "description": "Database Migration Consulting",
            "quantity": 5.0,
            "unit_price": 120.0,
            "total_price": 600.0
        }
    ],
    "subtotal": 1650.0,
    "tax_amount": 136.13,
    "total_amount": 1786.13,
    "payment_terms": "Net 30"
}

# Few-shot example for Resume extraction
FEW_SHOT_RESUME_INPUT = """
Alex Morgan
San Francisco, CA | alex.morgan@email.com | +1 (555) 234-5678 | linkedin.com/in/alexmorgan-dev

Summary:
Full-stack software engineer with 4+ years of experience building scalable microservices and data pipelines using Python, FastAPI, and PostgreSQL. Passionate about LLMs and distributed systems.

Experience:
Senior Software Engineer | DataStream Labs | Remote
July 2022 - Present
- Architected event-driven data streaming pipeline processing 10M+ daily events with Apache Kafka and Python.
- Reduced API response latency by 42% through query optimization and Redis caching.

Software Engineer | NextGen Apps | San Jose, CA
August 2020 - June 2022
- Developed RESTful APIs using FastAPI and Docker for fintech payment systems.
- Collaborated with cross-functional teams to integrate Stripe and Plaid SDKs.

Education:
University of California, Berkeley
Bachelor of Science in Computer Science | 2016 - 2020 | GPA: 3.8/4.0

Skills:
Python, JavaScript, TypeScript, FastAPI, Django, React, Docker, Kubernetes, PostgreSQL, AWS, Git, CI/CD

Projects:
- RAG Document QA Engine: Built an end-to-end vector search application using LangChain, OpenAI, and FAISS.
- Real-time Analytics Dashboard: Created a Streamlit and DuckDB visualization dashboard for telemetry logs.
"""

FEW_SHOT_RESUME_OUTPUT = {
    "document_type": "resume",
    "full_name": "Alex Morgan",
    "email": "alex.morgan@email.com",
    "phone": "+1 (555) 234-5678",
    "location": "San Francisco, CA",
    "linkedin_or_portfolio": "linkedin.com/in/alexmorgan-dev",
    "summary": "Full-stack software engineer with 4+ years of experience building scalable microservices and data pipelines using Python, FastAPI, and PostgreSQL. Passionate about LLMs and distributed systems.",
    "skills": [
        "Python", "JavaScript", "TypeScript", "FastAPI", "Django", "React",
        "Docker", "Kubernetes", "PostgreSQL", "AWS", "Git", "CI/CD"
    ],
    "work_experience": [
        {
            "company": "DataStream Labs",
            "role": "Senior Software Engineer",
            "start_date": "July 2022",
            "end_date": "Present",
            "location": "Remote",
            "responsibilities": [
                "Architected event-driven data streaming pipeline processing 10M+ daily events with Apache Kafka and Python.",
                "Reduced API response latency by 42% through query optimization and Redis caching."
            ]
        },
        {
            "company": "NextGen Apps",
            "role": "Software Engineer",
            "start_date": "August 2020",
            "end_date": "June 2022",
            "location": "San Jose, CA",
            "responsibilities": [
                "Developed RESTful APIs using FastAPI and Docker for fintech payment systems.",
                "Collaborated with cross-functional teams to integrate Stripe and Plaid SDKs."
            ]
        }
    ],
    "education": [
        {
            "institution": "University of California, Berkeley",
            "degree": "Bachelor of Science",
            "field_of_study": "Computer Science",
            "graduation_year": "2020",
            "gpa_or_grade": "3.8/4.0"
        }
    ],
    "projects": [
        {
            "title": "RAG Document QA Engine",
            "description": "Built an end-to-end vector search application using LangChain, OpenAI, and FAISS.",
            "technologies": ["LangChain", "OpenAI", "FAISS"],
            "link": None
        },
        {
            "title": "Real-time Analytics Dashboard",
            "description": "Created a Streamlit and DuckDB visualization dashboard for telemetry logs.",
            "technologies": ["Streamlit", "DuckDB"],
            "link": None
        }
    ],
    "certifications": []
}


def build_extraction_prompt(kind: str, text: str, schema_dict: dict) -> str:
    """
    Constructs a parameterized prompt template with few-shot demonstration
    and strict JSON schema enforcement.
    """
    is_invoice = (kind.lower() == "invoice")
    few_shot_input = FEW_SHOT_INVOICE_INPUT if is_invoice else FEW_SHOT_RESUME_INPUT
    few_shot_output = FEW_SHOT_INVOICE_OUTPUT if is_invoice else FEW_SHOT_RESUME_OUTPUT
    schema_str = json.dumps(schema_dict, indent=2)
    example_output_str = json.dumps(few_shot_output, indent=2)

    prompt = f"""You are an expert AI Information Extraction engine.
Your mission is to parse the provided unstructured document text and transform it into a strictly structured, valid JSON object conforming exactly to the JSON Schema below.

CRITICAL INSTRUCTIONS:
1. ONLY extract information directly mentioned in the document. Do NOT hallucinate, infer, or guess any facts.
2. If a field cannot be determined from the document, set its value to null (or empty array [] for list fields).
3. Ensure numbers (totals, quantities, prices) are clean numeric values (float/int), not strings with currency symbols.
4. Return ONLY valid, parseable JSON. Do not include markdown fences like ```json or any conversational text.

---
### TARGET JSON SCHEMA:
{schema_str}

---
### FEW-SHOT EXAMPLE:
[EXAMPLE INPUT DOCUMENT]:
{few_shot_input.strip()}

[EXAMPLE OUTPUT JSON]:
{example_output_str.strip()}

---
### ACTUAL DOCUMENT TO EXTRACT:
{text.strip()}

[ACTUAL OUTPUT JSON]:
"""
    return prompt.strip()

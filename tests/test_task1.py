import unittest
import json
from task1_json_extractor.schemas import Invoice, Resume, LineItem, WorkExperience, Education
from task1_json_extractor.prompts import build_extraction_prompt, FEW_SHOT_INVOICE_OUTPUT, FEW_SHOT_RESUME_OUTPUT


class TestTask1SchemasAndPrompts(unittest.TestCase):
    def test_invoice_schema_valid(self):
        valid_data = {
            "document_type": "invoice",
            "invoice_number": "INV-100",
            "invoice_date": "2025-01-01",
            "vendor_name": "Test Vendor",
            "customer_name": "Test Customer",
            "currency": "USD",
            "line_items": [
                {"description": "Item 1", "quantity": 2.0, "unit_price": 50.0, "total_price": 100.0}
            ],
            "subtotal": 100.0,
            "tax_amount": 10.0,
            "total_amount": 110.0
        }
        invoice = Invoice.model_validate(valid_data)
        self.assertEqual(invoice.invoice_number, "INV-100")
        self.assertEqual(len(invoice.line_items), 1)
        self.assertEqual(invoice.total_amount, 110.0)

    def test_resume_schema_valid(self):
        valid_data = {
            "document_type": "resume",
            "full_name": "Jane Doe",
            "email": "jane@example.com",
            "skills": ["Python", "FastAPI", "SQL"],
            "education": [
                {"institution": "Stanford University", "degree": "B.S. CS"}
            ],
            "work_experience": [
                {"company": "Tech Corp", "role": "Software Engineer"}
            ]
        }
        resume = Resume.model_validate(valid_data)
        self.assertEqual(resume.full_name, "Jane Doe")
        self.assertEqual(resume.email, "jane@example.com")
        self.assertIn("Python", resume.skills)

    def test_prompt_template_building(self):
        prompt = build_extraction_prompt(
            kind="Invoice",
            text="Invoice #123 for $500",
            schema_dict=Invoice.model_json_schema()
        )
        self.assertIn("TARGET JSON SCHEMA", prompt)
        self.assertIn("FEW-SHOT EXAMPLE", prompt)
        self.assertIn("Invoice #123 for $500", prompt)

    def test_few_shot_data_matches_pydantic_models(self):
        # Validates that our few-shot examples strictly satisfy the Pydantic schemas
        invoice = Invoice.model_validate(FEW_SHOT_INVOICE_OUTPUT)
        self.assertEqual(invoice.invoice_number, "ACS-2024-8841")

        resume = Resume.model_validate(FEW_SHOT_RESUME_OUTPUT)
        self.assertEqual(resume.full_name, "Alex Morgan")


if __name__ == "__main__":
    unittest.main()

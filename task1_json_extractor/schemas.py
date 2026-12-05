"""
Strict Pydantic schemas for Invoice and Resume structured data extraction.
"""
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict


class LineItem(BaseModel):
    """Individual invoiced line item."""
    description: str = Field(description="Description of the product or service")
    quantity: float = Field(default=1.0, description="Quantity billed")
    unit_price: float = Field(default=0.0, description="Unit price per item")
    total_price: float = Field(default=0.0, description="Total cost for this line item")


class Invoice(BaseModel):
    """Complete structured invoice model."""
    model_config = ConfigDict(extra="ignore")

    document_type: str = Field(default="invoice", description="Type of document")
    invoice_number: Optional[str] = Field(default=None, description="Invoice identifier/number")
    invoice_date: Optional[str] = Field(default=None, description="Date of issue")
    due_date: Optional[str] = Field(default=None, description="Payment due date")
    vendor_name: Optional[str] = Field(default=None, description="Name of billing company or vendor")
    vendor_address: Optional[str] = Field(default=None, description="Vendor address/contact")
    customer_name: Optional[str] = Field(default=None, description="Customer or billed-to entity")
    customer_address: Optional[str] = Field(default=None, description="Customer billing/shipping address")
    currency: Optional[str] = Field(default="USD", description="Currency symbol or code (USD, EUR, INR, etc.)")
    line_items: List[LineItem] = Field(default_factory=list, description="List of invoiced goods/services")
    subtotal: Optional[float] = Field(default=None, description="Subtotal before taxes/discounts")
    tax_amount: Optional[float] = Field(default=None, description="Tax or VAT amount")
    total_amount: Optional[float] = Field(default=None, description="Total amount due")
    payment_terms: Optional[str] = Field(default=None, description="Payment terms or instructions")


class Education(BaseModel):
    """Academic background entry."""
    institution: str = Field(description="University, college, or school name")
    degree: Optional[str] = Field(default=None, description="Degree obtained (e.g. B.S., B.Tech, M.S.)")
    field_of_study: Optional[str] = Field(default=None, description="Major, discipline, or field")
    graduation_year: Optional[str] = Field(default=None, description="Graduation year or span")
    gpa_or_grade: Optional[str] = Field(default=None, description="GPA or grade if mentioned")


class WorkExperience(BaseModel):
    """Professional work experience entry."""
    company: str = Field(description="Company or employer name")
    role: str = Field(description="Job title or designation")
    start_date: Optional[str] = Field(default=None, description="Start date")
    end_date: Optional[str] = Field(default=None, description="End date or 'Present'")
    location: Optional[str] = Field(default=None, description="Job location or Remote")
    responsibilities: List[str] = Field(default_factory=list, description="Key duties and achievements")


class Project(BaseModel):
    """Project entry."""
    title: str = Field(description="Project name")
    description: Optional[str] = Field(default=None, description="Short summary of the project")
    technologies: List[str] = Field(default_factory=list, description="Technologies / frameworks used")
    link: Optional[str] = Field(default=None, description="URL or repository link")


class Resume(BaseModel):
    """Complete structured resume model."""
    model_config = ConfigDict(extra="ignore")

    document_type: str = Field(default="resume", description="Type of document")
    full_name: Optional[str] = Field(default=None, description="Candidate full name")
    email: Optional[str] = Field(default=None, description="Email address")
    phone: Optional[str] = Field(default=None, description="Contact phone number")
    location: Optional[str] = Field(default=None, description="Current city/country")
    linkedin_or_portfolio: Optional[str] = Field(default=None, description="Portfolio, LinkedIn, or GitHub profile")
    summary: Optional[str] = Field(default=None, description="Professional summary or bio")
    skills: List[str] = Field(default_factory=list, description="List of technical, analytical, or domain skills")
    work_experience: List[WorkExperience] = Field(default_factory=list, description="Work history entries")
    education: List[Education] = Field(default_factory=list, description="Education background")
    projects: List[Project] = Field(default_factory=list, description="Key projects")
    certifications: List[str] = Field(default_factory=list, description="Certifications or credentials")

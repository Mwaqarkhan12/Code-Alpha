from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class EmployerCreate(SQLModel):
    company_name: str
    email: str
    phone: Optional[str] = None
    website: Optional[str] = None


class EmployerUpdate(SQLModel):
    company_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None


class EmployerRead(SQLModel):
    id: int
    company_name: str
    email: str
    phone: Optional[str]
    website: Optional[str]
    created_at: datetime


class CandidateCreate(SQLModel):
    full_name: str
    email: str
    phone: str
    location: str


class CandidateUpdate(SQLModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None


class CandidateRead(SQLModel):
    id: int
    full_name: str
    email: str
    phone: str
    location: str
    created_at: datetime


class ResumeCreate(SQLModel):
    candidate_id: int
    file_url: str


class ResumeUpdate(SQLModel):
    candidate_id: Optional[int] = None
    file_url: Optional[str] = None

class ResumeRead(SQLModel):
    id: int
    candidate_id: int
    file_url: str
    uploaded_at: datetime


class JobCreate(SQLModel):
    employer_id: int
    title: str
    description: str
    location: str
    salary: Optional[int] = None
    job_type: str
    experience: str


class JobUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[int] = None
    job_type: Optional[str] = None
    experience: Optional[str] = None
    is_active: Optional[bool] = None


class JobRead(SQLModel):
    id: int
    employer_id: int
    title: str
    description: str
    location: str
    salary: Optional[int]
    job_type: str
    experience: str
    is_active: bool
    created_at: datetime


class ApplicationCreate(SQLModel):
    job_id: int
    candidate_id: int
    resume_id: int

class ApplicationUpdate(SQLModel):
    status: Optional[str] = None


class ApplicationRead(SQLModel):
    id: int
    job_id: int
    candidate_id: int
    resume_id: int
    status: str
    applied_at: datetime


class JobSearch(SQLModel):
    title: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[str] = None
    experience: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
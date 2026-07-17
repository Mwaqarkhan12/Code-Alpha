from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Employer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    company_name: str
    email: str = Field(unique=True)
    phone: str | None = None
    website: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Candidate(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    email: str = Field(unique=True)
    phone: str
    location: str
    created_at: datetime = Field(default_factory=datetime.utcnow)



class Resume(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    candidate_id: int = Field(foreign_key="candidate.id")
    file_url: str
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)


class Job(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employer_id: int = Field(foreign_key="employer.id")
    title: str
    description: str
    location: str
    salary: int | None = None
    job_type: str
    experience: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Application(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    job_id: int = Field(foreign_key="job.id")
    candidate_id: int = Field(foreign_key="candidate.id")
    resume_id: int = Field(foreign_key="resume.id")
    status: str = "Pending"
    applied_at: datetime = Field(default_factory=datetime.utcnow)



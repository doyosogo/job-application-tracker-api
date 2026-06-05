from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

class ApplicationStatus(str, Enum):
    SAVED = "saved"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    OFFER = "offer"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"

class JobType(str, Enum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"
    INTERNSHIP = "internship"
    CONTRACT = "contract"
    GRADUATE_PROGRAM = "graduate_program"
    CASUAL = "casual"

class JobApplicationBase(BaseModel):
    job_title: str
    status: ApplicationStatus = ApplicationStatus.SAVED
    job_type: Optional[JobType] = None
    location: Optional[str] = None
    salary_range: Optional[str] = None
    applied_date: Optional[datetime] = None
    source: Optional[str] = None
    company_id: int

class JobApplicationCreate(JobApplicationBase):
    pass

class JobApplicationUpdate(BaseModel):
    job_title: Optional[str] = None
    status: Optional[ApplicationStatus] = None
    job_type: Optional[JobType] = None
    location: Optional[str] = None
    salary_range: Optional[str] = None
    applied_date: Optional[datetime] = None
    source: Optional[str] = None
    company_id: Optional[int] = None

class JobApplication(JobApplicationBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

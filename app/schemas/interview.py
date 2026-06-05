from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class InterviewType(str, Enum):
    PHONE_SCREEN = "phone_screen"
    TECHNICAL = "technical"
    BEHAVIOURAL = "behavioural"
    FINAL = "final"
    OTHER = "other"

class InterviewBase(BaseModel):
    stage_name: str
    scheduled_date: Optional[datetime] = None
    interviewer_name: Optional[str] = None
    interview_type: Optional[InterviewType] = None
    notes: Optional[str] = None
    completed: bool = False

class InterviewCreate(InterviewBase):
    pass

class InterviewUpdate(BaseModel):
    stage_name: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    interviewer_name: Optional[str] = None
    interview_type: Optional[InterviewType] = None
    notes: Optional[str] = None
    completed: Optional[bool] = None

class Interview(InterviewBase):
    id: int
    application_id: int
    created_at: datetime

    class Config:
        from_attributes = True

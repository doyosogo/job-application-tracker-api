from pydantic import BaseModel
from typing import Dict, List
from .application import JobApplication

class StatsSummary(BaseModel):
    total_applications: int
    total_by_status: Dict[str, int]
    total_by_job_type: Dict[str, int]
    total_interviews_scheduled: int
    total_offers: int
    total_rejections: int
    application_success_rate: float
    most_recent_applications: List[JobApplication]

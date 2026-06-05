from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.stats import StatsSummary
from app.services.stats_service import get_application_stats

router = APIRouter(prefix="/stats", tags=["Statistics"])

@router.get("/summary", response_model=StatsSummary)
def get_summary(db: Session = Depends(get_db)):
    return get_application_stats(db)

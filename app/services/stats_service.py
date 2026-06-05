from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.application import JobApplication, ApplicationStatus
from app.models.interview import Interview
from app.schemas.stats import StatsSummary

def get_application_stats(db: Session) -> StatsSummary:
    total_apps = db.query(JobApplication).count()
    
    # Status counts
    status_counts = db.query(JobApplication.status, func.count(JobApplication.id)).group_by(JobApplication.status).all()
    status_dict = {status: count for status, count in status_counts}
    
    # Job type counts
    type_counts = db.query(JobApplication.job_type, func.count(JobApplication.id)).group_by(JobApplication.job_type).all()
    type_dict = {jtype: count for jtype, count in type_counts if jtype}
    
    # Interviews scheduled (not completed or just total) - user asked for "total interviews scheduled"
    total_interviews = db.query(Interview).count()
    
    # Offers and Rejections
    total_offers = status_dict.get(ApplicationStatus.OFFER, 0)
    total_rejections = status_dict.get(ApplicationStatus.REJECTED, 0)
    
    # Success rate
    success_rate = (total_offers / total_apps * 100) if total_apps > 0 else 0
    
    # Most recent applications
    recent_apps = db.query(JobApplication).order_by(JobApplication.created_at.desc()).limit(5).all()
    
    return StatsSummary(
        total_applications=total_apps,
        total_by_status=status_dict,
        total_by_job_type=type_dict,
        total_interviews_scheduled=total_interviews,
        total_offers=total_offers,
        total_rejections=total_rejections,
        application_success_rate=round(success_rate, 2),
        most_recent_applications=recent_apps
    )

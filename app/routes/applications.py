from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.application import JobApplication as JobApplicationModel
from app.schemas.application import JobApplication, JobApplicationCreate, JobApplicationUpdate, ApplicationStatus, JobType

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.get("/", response_model=List[JobApplication])
def list_applications(
    status: Optional[ApplicationStatus] = None,
    company_id: Optional[int] = None,
    job_type: Optional[JobType] = None,
    source: Optional[str] = None,
    sort_by: Optional[str] = Query(None, pattern="^(applied_date|created_at)$"),
    db: Session = Depends(get_db)
):
    query = db.query(JobApplicationModel)
    
    if status:
        query = query.filter(JobApplicationModel.status == status)
    if company_id:
        query = query.filter(JobApplicationModel.company_id == company_id)
    if job_type:
        query = query.filter(JobApplicationModel.job_type == job_type)
    if source:
        query = query.filter(JobApplicationModel.source.ilike(f"%{source}%"))
        
    if sort_by == "applied_date":
        query = query.order_by(JobApplicationModel.applied_date.desc())
    else:
        query = query.order_by(JobApplicationModel.created_at.desc())
        
    return query.all()

@router.post("/", response_model=JobApplication, status_code=status.HTTP_201_CREATED)
def create_application(application: JobApplicationCreate, db: Session = Depends(get_db)):
    db_application = JobApplicationModel(**application.model_dump())
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

@router.get("/{application_id}", response_model=JobApplication)
def get_application(application_id: int, db: Session = Depends(get_db)):
    db_application = db.query(JobApplicationModel).filter(JobApplicationModel.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_application

@router.put("/{application_id}", response_model=JobApplication)
def update_application(application_id: int, application: JobApplicationUpdate, db: Session = Depends(get_db)):
    db_application = db.query(JobApplicationModel).filter(JobApplicationModel.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    update_data = application.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_application, key, value)
    
    db.commit()
    db.refresh(db_application)
    return db_application

@router.delete("/{application_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_application(application_id: int, db: Session = Depends(get_db)):
    db_application = db.query(JobApplicationModel).filter(JobApplicationModel.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    db.delete(db_application)
    db.commit()
    return None

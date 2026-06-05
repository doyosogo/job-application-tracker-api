from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.interview import Interview as InterviewModel
from app.schemas.interview import Interview, InterviewCreate, InterviewUpdate

router = APIRouter(tags=["Interviews"])

@router.get("/applications/{application_id}/interviews", response_model=List[Interview])
def list_interviews(application_id: int, db: Session = Depends(get_db)):
    return db.query(InterviewModel).filter(InterviewModel.application_id == application_id).all()

@router.post("/applications/{application_id}/interviews", response_model=Interview, status_code=status.HTTP_201_CREATED)
def create_interview(application_id: int, interview: InterviewCreate, db: Session = Depends(get_db)):
    db_interview = InterviewModel(**interview.model_dump(), application_id=application_id)
    db.add(db_interview)
    db.commit()
    db.refresh(db_interview)
    return db_interview

@router.put("/interviews/{interview_id}", response_model=Interview)
def update_interview(interview_id: int, interview: InterviewUpdate, db: Session = Depends(get_db)):
    db_interview = db.query(InterviewModel).filter(InterviewModel.id == interview_id).first()
    if not db_interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    update_data = interview.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_interview, key, value)
    
    db.commit()
    db.refresh(db_interview)
    return db_interview

@router.delete("/interviews/{interview_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_interview(interview_id: int, db: Session = Depends(get_db)):
    db_interview = db.query(InterviewModel).filter(InterviewModel.id == interview_id).first()
    if not db_interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    db.delete(db_interview)
    db.commit()
    return None

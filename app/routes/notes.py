from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.note import Note as NoteModel
from app.schemas.note import Note, NoteCreate, NoteUpdate

router = APIRouter(tags=["Notes"])

@router.get("/applications/{application_id}/notes", response_model=List[Note])
def list_notes(application_id: int, db: Session = Depends(get_db)):
    return db.query(NoteModel).filter(NoteModel.application_id == application_id).all()

@router.post("/applications/{application_id}/notes", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(application_id: int, note: NoteCreate, db: Session = Depends(get_db)):
    db_note = NoteModel(**note.model_dump(), application_id=application_id)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@router.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, note: NoteUpdate, db: Session = Depends(get_db)):
    db_note = db.query(NoteModel).filter(NoteModel.id == note_id).first()
    if not db_note:
        raise HTTPException(status_code=404, detail="Note not found")
    
    db_note.content = note.content
    db.commit()
    db.refresh(db_note)
    return db_note

@router.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    db_note = db.query(NoteModel).filter(NoteModel.id == note_id).first()
    if not db_note:
        raise HTTPException(status_code=404, detail="Note not found")
    
    db.delete(db_note)
    db.commit()
    return None

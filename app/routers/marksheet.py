from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

router = APIRouter(prefix="/marksheets", tags=["Marksheets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_marksheet(marksheet: schemas.MarksheetCreate, db: Session = Depends(get_db)):
    new_marksheet = models.Marksheet(**marksheet.dict())
    db.add(new_marksheet)
    db.commit()
    db.refresh(new_marksheet)
    return new_marksheet

@router.get("/")
def get_marksheets(db: Session = Depends(get_db)):
    return db.query(models.Marksheet).all()

@router.get("/{marksheet_id}")
def get_marksheet(marksheet_id: int, db: Session = Depends(get_db)):
    marksheet = db.query(models.Marksheet).filter(models.Marksheet.id == marksheet_id).first()
    if not marksheet:
        raise HTTPException(status_code=404, detail="Marksheet not found")
    return marksheet

@router.put("/{marksheet_id}")
def update_marksheet(marksheet_id: int, marksheet: schemas.MarksheetCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Marksheet).filter(models.Marksheet.id == marksheet_id).first()
    if not existing:
        raise HTTPException(status_code=404)

    existing.student_id = marksheet.student_id
    existing.subject = marksheet.subject
    existing.marks = marksheet.marks
    db.commit()
    return {"message": "Marksheet updated"}

@router.delete("/{marksheet_id}")
def delete_marksheet(marksheet_id: int, db: Session = Depends(get_db)):
    marksheet = db.query(models.Marksheet).filter(models.Marksheet.id == marksheet_id).first()
    if not marksheet:
        raise HTTPException(status_code=404)

    db.delete(marksheet)
    db.commit()
    return {"message": "Marksheet deleted"}
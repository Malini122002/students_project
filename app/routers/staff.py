from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

router = APIRouter(prefix="/staffs", tags=["Staffs"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_staff(staff: schemas.StaffCreate, db: Session = Depends(get_db)):
    new_staff = models.Staff(**staff.dict())
    db.add(new_staff)
    db.commit()
    db.refresh(new_staff)
    return new_staff

@router.get("/")
def get_staffs(db: Session = Depends(get_db)):
    return db.query(models.Staff).all()

@router.get("/{staff_id}")
def get_staff(staff_id: int, db: Session = Depends(get_db)):
    staff = db.query(models.Staff).filter(models.Staff.id == staff_id).first()
    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")
    return staff

@router.put("/{staff_id}")
def update_staff(staff_id: int, staff: schemas.StaffCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Staff).filter(models.Staff.id == staff_id).first()
    if not existing:
        raise HTTPException(status_code=404)

    existing.name = staff.name
    existing.role = staff.role
    existing.department = staff.department
    db.commit()
    return {"message": "Staff updated"}

@router.delete("/{staff_id}")
def delete_staff(staff_id: int, db: Session = Depends(get_db)):
    staff = db.query(models.Staff).filter(models.Staff.id == staff_id).first()
    if not staff:
        raise HTTPException(status_code=404)
    db.delete(staff)
    db.commit()
    return {"message": "Staff deleted"}
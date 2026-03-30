from pydantic import BaseModel
from typing import Optional

# -------- STUDENT --------
class StudentCreate(BaseModel):
    name: str
    age: int
    department: str

class StudentUpdate(BaseModel):
    name: Optional[str]
    age: Optional[int]
    department: Optional[str]

class StudentResponse(StudentCreate):
    id: int
    class Config:
        orm_mode = True
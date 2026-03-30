from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, Dict

app = FastAPI(title="College Management API")

# =========================
# MODELS (Schemas)
# =========================

class Student(BaseModel):
    name: str
    age: int
    department: str

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    department: Optional[str] = None


class Staff(BaseModel):
    name: str
    role: str
    department: str


class Subject(BaseModel):
    name: str
    credits: int


class Marksheet(BaseModel):
    student_id: int
    subject: str
    marks: int


# =========================
# IN‑MEMORY STORAGE
# =========================

students: Dict[int, Student] = {}
staffs: Dict[int, Staff] = {}
subjects: Dict[int, Subject] = {}
marksheets: Dict[int, Marksheet] = {}

# =========================
# HOME
# =========================

@app.get("/")
def home():
    return {
        "message": "College Management API running on Python 3.14",
        "routes": ["/students", "/staffs", "/subjects", "/marksheets"]
    }

# =========================
# STUDENTS ROUTES (CRUD)
# =========================

@app.post("/students/{student_id}")
def create_student(student_id: int, student: Student):
    students[student_id] = student
    return {"message": "Student created", "data": student}

@app.get("/students")
def get_all_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        return {"error": "Student not found"}
    return students[student_id]

@app.patch("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdate):
    if student_id not in students:
        return {"error": "Student not found"}

    existing = students[student_id]
    if student.name is not None:
        existing.name = student.name
    if student.age is not None:
        existing.age = student.age
    if student.department is not None:
        existing.department = student.department

    return {"message": "Student updated", "data": existing}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"error": "Student not found"}
    del students[student_id]
    return {"message": "Student deleted"}

# =========================
# STAFF ROUTES
# =========================

@app.post("/staffs/{staff_id}")
def create_staff(staff_id: int, staff: Staff):
    staffs[staff_id] = staff
    return staff

@app.get("/staffs")
def get_staffs():
    return staffs

@app.get("/staffs/{staff_id}")
def get_staff(staff_id: int):
    return staffs.get(staff_id, {"error": "Staff not found"})

@app.put("/staffs/{staff_id}")
def update_staff(staff_id: int, staff: Staff):
    if staff_id not in staffs:
        return {"error": "Staff not found"}
    staffs[staff_id] = staff
    return {"message": "Staff updated"}

@app.delete("/staffs/{staff_id}")
def delete_staff(staff_id: int):
    if staff_id not in staffs:
        return {"error": "Staff not found"}
    del staffs[staff_id]
    return {"message": "Staff deleted"}

# =========================
# SUBJECT ROUTES
# =========================

@app.post("/subjects/{subject_id}")
def create_subject(subject_id: int, subject: Subject):
    subjects[subject_id] = subject
    return subject

@app.get("/subjects")
def get_subjects():
    return subjects

@app.get("/subjects/{subject_id}")
def get_subject(subject_id: int):
    return subjects.get(subject_id, {"error": "Subject not found"})

@app.put("/subjects/{subject_id}")
def update_subject(subject_id: int, subject: Subject):
    if subject_id not in subjects:
        return {"error": "Subject not found"}
    subjects[subject_id] = subject
    return {"message": "Subject updated"}

@app.delete("/subjects/{subject_id}")
def delete_subject(subject_id: int):
    if subject_id not in subjects:
        return {"error": "Subject not found"}
    del subjects[subject_id]
    return {"message": "Subject deleted"}

# =========================
# MARKSHEET ROUTES
# =========================

@app.post("/marksheets/{marksheet_id}")
def create_marksheet(marksheet_id: int, marksheet: Marksheet):
    marksheets[marksheet_id] = marksheet
    return marksheet

@app.get("/marksheets")
def get_marksheets():
    return marksheets

@app.get("/marksheets/{marksheet_id}")
def get_marksheet(marksheet_id: int):
    return marksheets.get(marksheet_id, {"error": "Marksheet not found"})

@app.put("/marksheets/{marksheet_id}")
def update_marksheet(marksheet_id: int, marksheet: Marksheet):
    if marksheet_id not in marksheets:
        return {"error": "Marksheet not found"}
    marksheets[marksheet_id] = marksheet
    return {"message": "Marksheet updated"}

@app.delete("/marksheets/{marksheet_id}")
def delete_marksheet(marksheet_id: int):
    if marksheet_id not in marksheets:
        return {"error": "Marksheet not found"}
    del marksheets[marksheet_id]
    return {"message": "Marksheet deleted"}
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

# 1️⃣ Student Model
class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    department = Column(String)

# 2️⃣ Subject Model
class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    credits = Column(Integer)

# 3️⃣ Staff Model
class Staff(Base):
    __tablename__ = "staffs"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)
    department = Column(String)

# 4️⃣ Marksheet Model
class Marksheet(Base):
    __tablename__ = "marksheets"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    subject = Column(String)
    marks = Column(Integer)
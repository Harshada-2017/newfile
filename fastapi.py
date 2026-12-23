from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

uvicorn main:app --reload

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    email: str

@app.post("/student")
def add_student(student: Student):
    return {
        "message": "Student Registered Successfully",
        "student": student
    }
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Priya"},
    {"id": 3, "name": "Amit"}
]

@app.get("/students")
def get_students():
    return students
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Priya"}
]

@app.get("/student/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Priya"}
]

@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted"}

    return {"message": "Student not found"}
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int

students = {
    1: {"name": "Rahul", "age": 21}
}

@app.put("/student/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id in students:
        students[student_id] = student.dict()
        return {"message": "Student updated"}

    return {"message": "Student not found"}
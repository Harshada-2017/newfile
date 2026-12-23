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
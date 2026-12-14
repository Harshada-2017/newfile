
# from fastapi import FastAPI

# app = FastAPI()

# # Sample PG data
# properties = [
#     {
#         "id": 1,
#         "name": "Sunshine PG",
#         "location": "Kondhwa",
#         "rent": 8000
#     },
#     {
#         "id": 2,
#         "name": "Royal Hostel",
#         "location": "Katraj",
#         "rent": 6000
#     },
#     {
#         "id": 3,
#         "name": "Green PG",
#         "location": "Kondhwa",
#         "rent": 7500
#     }
# ]

# # Display all properties
# @app.get("/properties")
# def get_properties():
#     return properties

# # Search properties by location
# @app.get("/search")
# def search_property(location: str):

#     result = []

#     for property in properties:
#         if property["location"].lower() == location.lower():
#             result.append(property)

#     if len(result) == 0:
#         return {"message": "No PG found in this location"}

#     return result



# # Filter properties by maximum rent
# @app.get("/filter-rent")
# def filter_rent(max_rent: int):

#     result = []

#     for property in properties:
#         if property["rent"] <= max_rent:
#             result.append(property)

#     if len(result) == 0:
#         return {"message": "No PG found within this budget"}

#     return result

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Student data
students = {}

# Student model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Home route
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# Display all students
@app.get("/students")
def get_students():
    return students


# Display student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


# Add a new student
@app.post("/students/{student_id}")
def add_student(student_id: int, student: Student):
    if student_id in students:
        raise HTTPException(status_code=400, detail="Student already exists")

    students[student_id] = student
    return {"message": "Student added successfully", "student": student}


# Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    students[student_id] = student
    return {"message": "Student updated successfully", "student": student}


# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    del students[student_id]
    return {"message": "Student deleted successfully"}

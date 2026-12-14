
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

# 

# from fastapi import FastAPI
# from pydantic import BaseModel, Field

# app = FastAPI()

# class Employee(BaseModel):
#     name: str
#     age: int = Field(gt=18)
#     department: str
#     salary: float = Field(gt=0)


# employees = []


# @app.get("/")
# def home():
#     return {"message": "Employee Management System"}


# @app.post("/employees")
# def add_employee(employee: Employee):
#     employees.append(employee)
#     return {
#         "message": "Employee added successfully",
#         "employee": employee
#     }


# @app.get("/employees")
# def get_employees():
#     return employees


# @app.get("/employees/count")
# def employee_count():
#     return {"total_employees": len(employees)}


from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Simple Calculator API"}


@app.get("/add/{a}/{b}")
def addition(a: float, b: float):
    return {"result": a + b}


@app.get("/subtract/{a}/{b}")
def subtraction(a: float, b: float):
    return {"result": a - b}


@app.get("/multiply/{a}/{b}")
def multiplication(a: float, b: float):
    return {"result": a * b}


@app.get("/divide/{a}/{b}")
def division(a: float, b: float):
    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    return {"result": a / b}

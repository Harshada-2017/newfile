
from fastapi import FastAPI

app = FastAPI()


properties = []

@app.get("/")
def home():
    return {"message": "Welcome to PG and Hostel Finder"}


@app.post("/add-property")
def add_property(
    property_name: str,
    location: str,
    room_type: str,
    rent: int
):
    property = {
        "id": len(properties) + 1,
        "property_name": property_name,
        "location": location,
        "room_type": room_type,
        "rent": rent
    }

    properties.append(property)

    return {
        "message": "Property added successfully",
        "property": property
    }


@app.get("/properties")
def get_properties():
    return properties


@app.get("/properties/{property_id}")
def get_property(property_id: int):
    for property in properties:
        if property["id"] == property_id:
            return property

    return {"message": "Property not found"}

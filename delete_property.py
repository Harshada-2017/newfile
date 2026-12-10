
from fastapi import FastAPI

app = FastAPI()

properties = [
    {"id": 1, "name": "Sunshine PG", "rent": 8000},
    {"id": 2, "name": "Royal Hostel", "rent": 6000},
    {"id": 3, "name": "Green PG", "rent": 7500}
]

@app.delete("/delete-property/{property_id}")
def delete_property(property_id: int):

    for property in properties:
        if property["id"] == property_id:
            properties.remove(property)

            return {
                "message": "Property deleted successfully"
            }

    return {
        "message": "Property not found"
    }

@app.get("/properties")
def get_properties():
    return properties


from fastapi import FastAPI

app = FastAPI()

# Sample PG data
properties = [
    {
        "id": 1,
        "name": "Sunshine PG",
        "location": "Kondhwa",
        "rent": 8000
    },
    {
        "id": 2,
        "name": "Royal Hostel",
        "location": "Katraj",
        "rent": 6000
    },
    {
        "id": 3,
        "name": "Green PG",
        "location": "Kondhwa",
        "rent": 7500
    }
]

# Display all properties
@app.get("/properties")
def get_properties():
    return properties

# Search properties by location
@app.get("/search")
def search_property(location: str):

    result = []

    for property in properties:
        if property["location"].lower() == location.lower():
            result.append(property)

    if len(result) == 0:
        return {"message": "No PG found in this location"}

    return result



# Filter properties by maximum rent
@app.get("/filter-rent")
def filter_rent(max_rent: int):

    result = []

    for property in properties:
        if property["rent"] <= max_rent:
            result.append(property)

    if len(result) == 0:
        return {"message": "No PG found within this budget"}

    return result

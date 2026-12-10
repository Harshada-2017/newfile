
from fastapi import FastAPI

app = FastAPI()

properties = [
    {"id": 1, "name": "Sunshine PG", "rent": 8000},
    {"id": 2, "name": "Royal Hostel", "rent": 6000},
    {"id": 3, "name": "Green PG", "rent": 7500}
]

@app.get("/filter-rent")
def filter_rent(max_rent: int):

    result = []

    for property in properties:
        if property["rent"] <= max_rent:
            result.append(property)

    return result

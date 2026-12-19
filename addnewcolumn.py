import pandas as pd

data = {
    "Name": ["Amit", "Priya", "Rahul"],
    "Marks": [80, 90, 70]
}

df = pd.DataFrame(data)

df["Grade"] = ["B", "A", "C"]

print(df)
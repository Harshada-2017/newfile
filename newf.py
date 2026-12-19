import pandas as pd

# Create a dictionary
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Age": [21, 22, 20, 23],
    "Marks": [85, 90, 78, 95]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display data
print(df)

# Display first two rows
print(df.head(2))

# Display information
print(df.info())

# Display statistical information
print(df.describe())

# Display only names
print(df["Name"])

# Filter students with marks above 80
print(df[df["Marks"] > 80])
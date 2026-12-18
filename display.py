import pandas as pd

data = {
    'Name': ['Amit', 'Rahul', 'Priya'],
    'Marks': [80, 75, 90]
}

df = pd.DataFrame(data)

print("First two rows:")
print(df.head(2))

print("Last two rows:")
print(df.tail(2))

print("Information:")
print(df.info())

print("Description:")
print(df.describe())
import pandas as pd

data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Sneha'],
    'Age': [21, 22, 20, 23],
    'Marks': [80, 75, 90, 85]
}

df = pd.DataFrame(data)

print(df)
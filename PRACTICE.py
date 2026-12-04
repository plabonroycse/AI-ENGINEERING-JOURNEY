import pandas as pd

data = {
    "Name": ["Ankan", "Rahim", "Karim", "Hasan", "Sakib", "Nabil"],
    "Age": [21, 20, 22, 21, 23, 20],
    "Marks": [90, 85, 78, 88, 95, 82]
}

df = pd.DataFrame(data)

print(df.info())
print(df.describe())
print(df["Marks"].describe())
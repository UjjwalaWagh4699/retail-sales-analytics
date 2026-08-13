import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df.head())
print(df.shape)

print(df.isnull().sum())

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

for col in df.select_dtypes("object"):
    df[col] = df[col].str.strip().str.lower()

print(df.head())
print(df.shape)
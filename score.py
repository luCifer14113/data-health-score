import pandas as pd

df = pd.read_csv("students.csv")

missing_count = df.isna().sum().sum()
duplicate_count = df.duplicated().sum()

missing_percent = missing_count / df.size * 100
duplicate_percent = duplicate_count / len(df) * 100
score = 100 - missing_percent - duplicate_percent

print("Missing cells:", missing_count)
print("Duplicate rows:", duplicate_count)
print("Health score:", round(score, 1))

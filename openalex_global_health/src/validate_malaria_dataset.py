import pandas as pd
from pathlib import Path

# Locate dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "malaria_awards_2015_2025.csv"

df = pd.read_csv(file_path)

print("DATASET OVERVIEW")
print("----------------")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nDUPLICATE CHECK")
print("----------------")
print("Duplicate award IDs:", df["award_id"].duplicated().sum())
print("Duplicate award names:", df["award_name"].duplicated().sum())

print("\nMISSING VALUES")
print("---------------")
print(df.isnull().sum())

print("\nYEAR COVERAGE")
print("-------------")
print(df["start_year"].value_counts().sort_index())

print("\nFUNDING DATA")
print("------------")
print("Missing amounts:", df["amount"].isnull().sum())
print("Missing currencies:", df["currency"].isnull().sum())

print("\nFUNDERS")
print("-------")
print("Unique funders:", df["funder_id"].nunique())
print(df["funder_name"].value_counts().head(10))
import pandas as pd

df = pd.read_csv("openalex_global_health/data/awards_sample.csv")

print("Dataset dimensions:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 10 awards:")
print(df.head(10))

print("\nSummary statistics:")
print(df.describe(include="all"))

print("\nMissing values:")
print(df.isnull().sum())

print("\nUnique currencies:")
print(df["currency"].value_counts(dropna=False))

print("\nTop 10 funders:")
print(df["funder_name"].value_counts().head(10))

print("\nAward dates:")
print(df["start_date"].describe())

print("Unique start dates:", df["start_date"].nunique())

print("\nMost common start dates:")
print(df["start_date"].value_counts().head(10))

print("Earliest:", df["start_date"].min())
print("Latest:", df["start_date"].max())

print("\nAll start dates:")
print(df["start_date"].value_counts().sort_index().to_string())
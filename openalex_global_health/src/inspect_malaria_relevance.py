import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "malaria_awards_2015_2025.csv"

df = pd.read_csv(file_path)

sample = df.sample(n=10, random_state=42)

for _, row in sample.iterrows():
    print("\nAward:", row["award_name"])
    print("Keywords:", row["keywords"])
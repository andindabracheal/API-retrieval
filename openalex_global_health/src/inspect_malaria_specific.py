import pandas as pd
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "data" / "malaria_awards_classified.csv"

df = pd.read_csv(input_file)

sample = df[
    df["relevance"] == "Malaria-specific"
].sample(n=20, random_state=42)

for _, row in sample.iterrows():
    try:
        keywords = json.loads(row["keywords"])
        keyword_names = [
            item.get("display_name", "")
            for item in keywords
        ]
    except (ValueError, TypeError):
        keyword_names = []

    print("\nAWARD:", row["award_name"])
    print("KEYWORDS:", ", ".join(keyword_names[:8]))
    print("-" * 60)
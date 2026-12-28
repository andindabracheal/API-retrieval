
import pandas as pd
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "data" / "malaria_awards_final_screened.csv"

df = pd.read_csv(input_file)

review = df[
    df["screening_decision"] == "Review"
]

sample = review.sample(
    n=min(25, len(review)),
    random_state=42
)

for _, row in sample.iterrows():
    try:
        keywords = json.loads(row["keywords"])
        keyword_names = [
            item.get("display_name", "")
            for item in keywords
            if isinstance(item, dict)
        ]
    except (ValueError, TypeError):
        keyword_names = []

    print("\nAWARD:", row["award_name"])
    print("KEYWORDS:", ", ".join(keyword_names[:10]))
    print("REASON:", row["screening_reason"])
    print("-" * 70)

print(f"\nSample inspected: {len(sample)}")
print(f"Total awards requiring review: {len(review)}")

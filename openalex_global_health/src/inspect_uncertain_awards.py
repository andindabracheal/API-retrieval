import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "malaria_awards_classified.csv"
)

df = pd.read_csv(file_path)

uncertain = df[
    df["relevance"] == "Needs manual review"
]

print("Records requiring review:", len(uncertain))

sample = uncertain.sample(
    n=min(15, len(uncertain)),
    random_state=42
)

for _, row in sample.iterrows():
    print("\nAward:", row["award_name"])
    print("Keywords:", row["keywords"])
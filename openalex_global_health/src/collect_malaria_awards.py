import requests
import pandas as pd
import time
import math
import json
from pathlib import Path

url = "https://api.openalex.org/awards"

params = {
    "search": "malaria",
    "filter": "start_year:>2014,start_year:<2026",
    "per_page": 200,
    "page": 1
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

data = response.json()

total = data["meta"]["count"]
total_pages = math.ceil(total / 200)

print("Total matching awards:", total)
print("Pages to retrieve:", total_pages)

all_awards = []
seen_ids = set()

for page in range(1, total_pages + 1):

    print(f"Retrieving page {page}/{total_pages}")

    params["page"] = page

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    awards = response.json()["results"]

    for award in awards:

        award_id = award.get("id")

        if award_id in seen_ids:
            continue

        seen_ids.add(award_id)

        funder = award.get("funder") or {}

        all_awards.append({
            "award_id": award_id,
            "award_name": award.get("display_name"),
            "amount": award.get("amount"),
            "currency": award.get("currency"),
            "start_date": award.get("start_date"),
            "start_year": award.get("start_year"),
            "end_date": award.get("end_date"),
            "funder_name": funder.get("display_name"),
            "funder_id": funder.get("id"),
            "keywords": json.dumps(award.get("keywords")),
            "topics": json.dumps(award.get("topics")),
            "primary_topic": json.dumps(award.get("primary_topic")),
            "sdgs": json.dumps(
                award.get("sustainable_development_goals")
            ),
            "institutions": json.dumps(
                award.get("institution_awarded")
            )
        })

    time.sleep(0.2)

df = pd.DataFrame(all_awards)

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data"
data_folder.mkdir(exist_ok=True)

output = data_folder / "malaria_awards_2015_2025.csv"
df.to_csv(output, index=False)

print("\nCOLLECTION COMPLETE")
print("Records collected:", len(df))
print("Dataset dimensions:", df.shape)
print("Saved to:", output)
print("\nAwards by year:")
print(df["start_year"].value_counts().sort_index())
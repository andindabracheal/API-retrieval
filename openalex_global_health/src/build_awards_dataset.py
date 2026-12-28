import requests
import pandas as pd
import time
from pathlib import Path

# OpenAlex API
BASE_URL = "https://api.openalex.org/awards"

# Download settings
PER_PAGE = 100
MAX_PAGES = 10  # 10 pages x 100 records = 1,000 awards

all_awards = []
seen_ids = set()

for page in range(1, MAX_PAGES + 1):

    print(f"Retrieving page {page} of {MAX_PAGES}...")

    params = {
        "per_page": PER_PAGE,
        "page": page
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=60
        )

        response.raise_for_status()
        data = response.json()

    except requests.exceptions.RequestException as error:
        print(f"Error retrieving page {page}: {error}")
        break

    awards = data.get("results", [])

    if not awards:
        print("No more records available.")
        break

    for award in awards:

        award_id = award.get("id")

        # Avoid duplicate records
        if award_id in seen_ids:
            continue

        seen_ids.add(award_id)

        funder = award.get("funder") or {}

        # Extract award information
        record = {
            "award_id": award_id,
            "award_name": award.get("display_name"),
            "amount": award.get("amount"),
            "currency": award.get("currency"),
            "start_date": award.get("start_date"),
            "end_date": award.get("end_date"),
            "funder_name": funder.get("display_name"),
            "funder_id": funder.get("id")
        }

        all_awards.append(record)

    print(f"Records collected so far: {len(all_awards)}")

    time.sleep(0.2)


# Convert records into a DataFrame
df = pd.DataFrame(all_awards)

# Create the data folder if it does not exist
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data"
data_folder.mkdir(exist_ok=True)

# Save dataset
output_file = data_folder / "awards_sample.csv"
df.to_csv(output_file, index=False)

# Final report
print("\nDOWNLOAD COMPLETE")
print("---------------------------")
print(f"Total awards retrieved: {len(df)}")
print(f"Dataset saved to: {output_file}")

print("\nDataset dimensions:")
print(df.shape)

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())
import requests

url = "https://api.openalex.org/awards"
params = {"per_page": 100}

response = requests.get(url, params=params)
data = response.json()

awards = data["results"]

fields = [
    "display_name",
    "amount",
    "currency",
    "start_date",
    "end_date",
    "funder"
]

    
for field in fields:
    missing = sum(
        1 for award in awards
        if award.get(field) is None
    )

    percentage = (missing / len(awards)) * 100

    print(f"{field}:")
    print(f"  Missing: {missing}")
    print(f"  Completeness: {100 - percentage:.1f}%")


from collections import Counter

funder_names = [
    award["funder"]["display_name"]
    for award in awards
    if award.get("funder")
]

funder_counts = Counter(funder_names)

print("\nTop funders in our sample:")

for funder, count in funder_counts.most_common(10):
    print(f"{funder}: {count}")

countries = [
    award["funder"].get("country_code")
    for award in awards
    if award.get("funder")
]

country_counts = Counter(
    country for country in countries if country
)

print("\nFunder countries:")

for country, count in country_counts.most_common(10):
    print(f"{country}: {count}")

print("\nExample funder record:")
print(awards[0]["funder"])
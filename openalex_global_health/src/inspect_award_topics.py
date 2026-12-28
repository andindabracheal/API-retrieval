import requests

url = "https://api.openalex.org/awards"

params = {
    "filter": "start_year:2025",
    "per_page": 3
}

response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()

for award in data["results"]:
    print("\n" + "=" * 60)

    for field, value in award.items():
        print(f"\n{field}: {value}")
import requests

url = "https://api.openalex.org/awards"

params = {
    "search": "malaria",
    "filter": "start_year:>2014,start_year:<2026",
    "per_page": 10,
    "sort": "start_year"
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

data = response.json()

print("Total matching awards:", data["meta"]["count"])

for award in data["results"]:
    print(
        award.get("start_year"),
        award.get("display_name"),
        (award.get("funder") or {}).get("display_name")
    )
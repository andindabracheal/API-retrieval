import requests

url = "https://api.openalex.org/awards"

params = {
    "filter": "start_year:>2014,start_year:<2026",
    "per_page": 10
}

response = requests.get(url, params=params)

print("Status:", response.status_code)

if response.status_code == 200:
    data = response.json()

    print("Total matching awards:", data["meta"]["count"])

    for award in data["results"]:
        print(
            award.get("display_name"),
            award.get("start_year")
        )
else:
    print(response.text)
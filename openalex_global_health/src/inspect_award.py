import requests

url = "https://api.openalex.org/awards"
params = {"per_page": 5}

response = requests.get(url, params=params)
data = response.json()

for award in data["results"]:
    print("\nAWARD:", award["display_name"])
    print("Amount:", award.get("amount"))
    print("Currency:", award.get("currency"))
    print("Start date:", award.get("start_date"))
    print("End date:", award.get("end_date"))
    print("Funder:", award.get("funder"))
import requests

url = "https://api.openalex.org/awards"

params = {
    "per_page": 10
}

response = requests.get(url, params=params)

print("Status:", response.status_code)

data = response.json()

print("Total records:", data["meta"]["count"])

print("First award:")

print(data["results"][0]["display_name"])
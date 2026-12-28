import requests

funder_id = "F4320338453"

url = f"https://api.openalex.org/funders/{funder_id}"

response = requests.get(url)
funder = response.json()

print("Funder:", funder.get("display_name"))
print("Country:", funder.get("country_code"))
print("Alternative names:", funder.get("alternate_titles"))
print("Homepage:", funder.get("homepage_url"))
print("Works count:", funder.get("works_count"))

print("\nAll available fields:")

for key, value in funder.items():
    print(key, ":", value)
    
print("\nFunder identifiers:")

for key, value in funder.get("ids", {}).items():
    print(key, ":", value)

print("\nCountry code:", funder.get("country_code"))
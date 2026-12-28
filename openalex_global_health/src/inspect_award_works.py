import requests

url = "https://api.openalex.org/works"

params = {
    "filter": "awards.id:G742869424",
    "per_page": 5
}

response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()

print("Linked publications:", data["meta"]["count"])

for work in data["results"]:
    print("\n" + "=" * 50)
    print("Title:", work.get("title"))
    print("Publication year:", work.get("publication_year"))
    print("DOI:", work.get("doi"))

    print("Institutions:")

    for authorship in work.get("authorships", []):
        for institution in authorship.get("institutions", []):
            print(
                institution.get("display_name"),
                institution.get("country_code")
            )

    print("Topics:")

    for topic in work.get("topics", []):
        print(topic.get("display_name"))
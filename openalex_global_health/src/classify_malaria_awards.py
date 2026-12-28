
import pandas as pd
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "data" / "malaria_awards_2015_2025.csv"
output_file = project_folder / "data" / "malaria_awards_classified.csv"

df = pd.read_csv(input_file)

# Explicit malaria-related terms
malaria_terms = [
    "malaria",
    "plasmodium",
    "antimalarial",
    "plasmodial",
    "sporozoite",
    "gametocyte",
    "pfcrt",
    "kelch13",
    "plasmodium falciparum",
    "plasmodium vivax"
]

# Related terms requiring manual assessment
related_terms = [
    "anopheles",
    "mosquito vector",
    "malaria vector",
    "insecticide-treated net",
    "insecticide treated net",
    "parasite transmission",
    "parasite resistance",
    "antiparasitic drug",
    "parasitology"
]

def get_keyword_text(value):
    try:
        keywords = json.loads(value)
        if isinstance(keywords, list):
            return " ".join(
                item.get("display_name", "")
                for item in keywords
                if isinstance(item, dict)
            ).lower()
    except (ValueError, TypeError):
        pass

    return ""

def classify_award(row):
    title = str(row["award_name"]).lower()
    keywords = get_keyword_text(row.get("keywords", ""))
    text = title + " " + keywords

    if any(term in text for term in malaria_terms):
        return "Malaria-specific"

    if any(term in text for term in related_terms):
        return "Related research - manual review"

    return "No explicit malaria evidence - manual review"


df["relevance"] = df.apply(classify_award, axis=1)

df.to_csv(output_file, index=False)

print("\nCLASSIFICATION RESULTS")
print("----------------------")
print(df["relevance"].value_counts())

print("\nPERCENTAGE DISTRIBUTION")
print("-----------------------")
print(
    (df["relevance"].value_counts(normalize=True) * 100).round(2)
)

print(f"\nSaved to: {output_file}")

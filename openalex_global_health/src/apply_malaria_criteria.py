
import pandas as pd
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "data" / "malaria_awards_classified.csv"
output_file = project_folder / "data" / "malaria_awards_final_screened.csv"

df = pd.read_csv(input_file)


def extract_keywords(value):
    try:
        items = json.loads(value)
        if isinstance(items, list):
            return " ".join(
                item.get("display_name", "")
                for item in items
                if isinstance(item, dict)
            ).lower()
    except (ValueError, TypeError):
        pass

    return ""


def screen_award(row):
    title = str(row["award_name"]).lower()
    keywords = extract_keywords(row.get("keywords", ""))
    text = title + " " + keywords

    malaria_evidence = [
        "malaria", "plasmodium", "antimalarial",
        "plasmodial", "sporozoite", "gametocyte",
        "pfcrt", "kelch13"
    ]

    if not any(term in text for term in malaria_evidence):
        return pd.Series(["Exclude", "No explicit malaria evidence"])

    # Identify awards with a meaningful malaria focus
    strong_focus = [
        "malaria", "plasmodium", "antimalarial",
        "plasmodial", "sporozoite", "gametocyte",
        "pfcrt", "kelch13"
    ]

    # Identify possible broad or multi-disease awards
    broad_terms = [
        "hiv", "tuberculosis", "chagas",
        "schistosomiasis", "neglected tropical diseases",
        "tropical parasitic diseases"
    ]

    if any(term in text for term in broad_terms):
        return pd.Series(["Review", "Possible multi-disease award"])

    if any(term in title for term in strong_focus):
        return pd.Series(["Include", "Malaria explicitly identified in title"])

    return pd.Series(["Include", "Malaria identified in keywords"])


df[["screening_decision", "screening_reason"]] = df.apply(
    screen_award, axis=1
)

df.to_csv(output_file, index=False)

print("\nSCREENING RESULTS")
print("-----------------")
print(df["screening_decision"].value_counts())

print("\nSCREENING REASONS")
print("-----------------")
print(df["screening_reason"].value_counts())

print(f"\nSaved dataset: {output_file}")

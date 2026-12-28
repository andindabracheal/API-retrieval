# API-retrieval
# Mapping Malaria Research Funding Globally (2015–2025)

**An OpenAlex API data retrieval, processing and exploratory analysis project using Python.**

## Overview

This project explores malaria-related research award records indexed in [OpenAlex](https://openalex.org/), covering the period 2015–2025.

The project demonstrates how research funding metadata can be retrieved through an API, processed into structured datasets, assessed for quality and screened using keyword-based classification.

Malaria is used as a demonstration case study to develop a reproducible workflow that could be extended to other global health research areas.

## Objectives

1. Retrieve malaria-related award records from the OpenAlex API.
2. Implement API pagination and date filtering.
3. Process and structure retrieved JSON records using Python.
4. Assess data completeness and identify missing values.
5. Identify funders represented in the retrieved records.
6. Develop and evaluate a preliminary award classification and screening approach.

## Data source

The project uses the OpenAlex Awards API.

- **Source:** https://api.openalex.org/awards
- **Study period:** 2015–2025
- **Search focus:** Malaria-related awards
- **Programming language:** Python
- **Main libraries:** pandas, json, pathlib

## Data collection

The API retrieval process used search terms and date filters to identify potentially relevant awards.

Pagination was implemented to retrieve records across multiple requests. The retrieved records were consolidated and deduplicated using their OpenAlex award identifiers.

The resulting dataset contained:

| Metric | Result |
|---|---:|
| Retrieved records | 5,489 |
| Unique award IDs | 5,489 |
| Duplicate award IDs | 0 |
| Unique funders | 227 |
| Dataset dimensions | 5,489 × 14 |

## Data processing and validation

The retrieved data were converted into a structured CSV dataset.

The extracted fields included:

- Award name and identifier
- Award amount and currency
- Start and end dates
- Funder name and identifier
- Keywords and research topics
- Primary research topic
- Sustainable Development Goals
- Awarded institutions

Data quality checks identified missing values:

| Variable | Missing records |
|---|---:|
| Award amount | 549 |
| Currency | 323 |
| Start date | 94 |
| End date | 696 |

Missing funding amounts were treated as unavailable information rather than zero funding.

## Award classification and screening

A preliminary rule-based classification system was developed using award titles and associated keywords.

Initial classification:

| Classification | Records |
|---|---:|
| Malaria-specific wording | 4,727 |
| Related research requiring review | 48 |
| No explicit malaria evidence | 714 |

A second screening stage produced:

| Screening decision | Records |
|---|---:|
| Include | 4,320 |
| Review | 407 |
| Exclude | 762 |
| **Total** | **5,489** |

Samples from the included and review categories were manually inspected to assess the classification approach.

These results are preliminary. Keyword matching does not establish that every retrieved award is genuinely focused on malaria.

## Preliminary funder findings

The dataset contained 227 unique funders. Some of the most frequently represented included:

| Funder | Award records |
|---|---:|
| National Institute of Allergy and Infectious Diseases | 843 |
| Bill and Melinda Gates Foundation | 730 |
| Wellcome Trust | 358 |
| Medical Research Council | 258 |
| Japan Society for the Promotion of Science | 235 |

These figures represent indexed award records, not verified funding totals.

## Project structure

The working project is organised as follows:

```text
openalex_global_health/
│
├── data/
│   ├── malaria_awards_2015_2025.csv
│   ├── malaria_awards_classified.csv
│   └── malaria_awards_final_screened.csv
│
├── src/
│   ├── openalex_test.py
│   ├── inspect_award.py
│   ├── check_missing_data.py
│   ├── inspect_funder.py
│   ├── build_awards_dataset.py
│   ├── explore_dataset.py
│   ├── test_award_filters.py
│   ├── inspect_award_topics.py
│   ├── inspect_award_works.py
│   ├── test_health_search.py
│   ├── collect_malaria_awards.py
│   ├── validate_malaria_dataset.py
│   ├── inspect_malaria_relevance.py
│   ├── classify_malaria_awards.py
│   ├── inspect_malaria_specific.py
│   ├── apply_malaria_criteria.py
│   └── inspect_multi_disease_awards.py
│
└── README.md
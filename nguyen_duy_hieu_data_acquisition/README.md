# Nguyen Duy Hieu - Data Acquisition

## Purpose

This folder contains the Data Acquisition work for the DA10 RAG travel assistant project.

The goal is to collect structured knowledge about Vin ecosystem destinations:

- Vinpearl hotels and resorts
- VinWonders entertainment parks
- FAQ pages
- Travel articles
- Customer reviews from allowed third-party sources

## Folder Structure

```text
nguyen_duy_hieu_data_acquisition/
├── docs/
│   └── sprint_plan.md
├── sources/
│   └── source_inventory.csv
├── schemas/
│   └── raw_record_schema.json
├── crawler/
│   ├── hotel_crawler.py
│   ├── faq_crawler.py
│   └── article_crawler.py
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       └── README.md
└── reports/
    └── crawl_report.md
```

## Data Flow

```text
Website
↓
Crawler
↓
Raw JSON/CSV
↓
Clean Data
↓
Chunking
↓
Embedding
↓
Vector DB
↓
RAG
```

## Main Deliverables

- `sources/source_inventory.csv`
- `schemas/raw_record_schema.json`
- `crawler/`
- `data/raw/`
- `data/processed/`
- `reports/crawl_report.md`

# Sprint Plan - Nguyen Duy Hieu

## Role

Data Acquisition.

---

# Sprint 1 - Foundation & Architecture

## Goal

Build the data source inventory and crawler structure.

## Tasks

- Survey data sources.
- List websites to crawl.
- Define target data fields.
- Prepare crawler folder structure.
- Test crawl official websites first.

## Output

```text
sources/source_inventory.csv
crawler/
schemas/raw_record_schema.json
```

---

# Sprint 2 - Module Development

## Goal

Collect initial raw data from official sources.

## Tasks

- Crawl hotels.
- Crawl resorts.
- Crawl theme parks.
- Save raw data as JSON/CSV.

## Output

```text
data/raw/hotels.jsonl
data/raw/resorts.jsonl
data/raw/theme_parks.jsonl
```

---

# Sprint 3 - Integration

## Goal

Expand dataset for RAG.

## Tasks

- Crawl FAQ.
- Crawl travel articles.
- Crawl reviews if allowed by mentor.
- Prepare data for cleaning and chunking.

## Output

```text
data/raw/faq.jsonl
data/raw/articles.jsonl
data/raw/reviews.jsonl
data/processed/rag_documents.jsonl
```

---

# Sprint 4 - Evaluation & Demo

## Goal

Report crawl result and hand over dataset.

## Tasks

- Count crawled websites.
- Count raw records.
- Count processed RAG documents.
- Report crawl errors and limitations.

## Output

```text
reports/crawl_report.md
```

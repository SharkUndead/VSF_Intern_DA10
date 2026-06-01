# Crawl Report - Nguyen Duy Hieu

## Scope

Data Acquisition for Vin ecosystem travel RAG assistant.

## Sources

| Source | Status | Data |
|---|---|---|
| Vinpearl Official | In progress | Hotels, resorts, amenities, policies |
| VinWonders Official | In progress | Theme parks, zones, games, shows, FAQ |
| Agoda | Planned | Reviews and ratings |
| Tripadvisor | Optional | Reviews |
| Klook | Optional | Tickets and reviews |

## Crawl Summary

| Metric | Value |
|---|---:|
| Websites crawled | 3 |
| Raw records | 89 |
| Processed RAG documents | 0 |
| Failed URLs | 0 for VinWonders test URLs |

## Notes

- Start with official sources before Agoda.
- Agoda should be crawled later with Selenium or Playwright because the page is dynamic.
- Every record must include source URL and crawled timestamp.
- Vinpearl hotel pages returned `403 Forbidden` with simple `requests`; handle this later with Selenium/Playwright or approved browser automation.

## Test Crawl Result

| Crawler | Test URLs | Output | Records |
|---|---:|---|---:|
| `hotel_crawler.py` | 0 hotel URLs in current clean seed | `data/raw/hotels_raw.json` | 0 |
| `faq_crawler.py` | 3 VinWonders URLs | `data/raw/faq_raw.json` | 86 |
| `article_crawler.py` | 3 VinWonders URLs | `data/raw/articles_raw.json` | 3 |

# Test Crawl Result

## Date

2026-06-01

## Tested URLs

```text
https://vinwonders.com/en/vinwonders-phu-quoc/?lang=en
https://vinwonders.com/en/vinwonders-nha-trang/?lang=en
https://vinwonders.com/en/vinwonders-nam-hoi-an/?lang=en
```

## Result

| Crawler | Output file | Records |
|---|---|---:|
| `hotel_crawler.py` | `data/raw/hotels_raw.json` | 0 |
| `faq_crawler.py` | `data/raw/faq_raw.json` | 86 |
| `article_crawler.py` | `data/raw/articles_raw.json` | 3 |

## Vinpearl Hotel Test

Vinpearl hotel pages were also tested with `hotel_crawler.py`, but simple HTTP requests returned `403 Forbidden`.

Recommended next step:

```text
Use Selenium or Playwright for Vinpearl/Agoda pages that block requests.
```

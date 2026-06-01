from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
import urllib3
from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
URL_FILE = ROOT / "config" / "sample_urls.json"
OUT_FILE = ROOT / "data" / "raw" / "articles_raw.json"

HEADERS = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9,vi;q=0.8"}
ARTICLE_KEYWORDS = ("/travel-guide/", "/news/", "/blog/", "/experience/", "/discovery/")


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def stable_id(*parts: str) -> str:
    return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:12]


def meta_content(soup: BeautifulSoup, key: str) -> str:
    tag = soup.find("meta", attrs={"name": key}) or soup.find("meta", attrs={"property": key})
    return clean_text(tag.get("content", "")) if tag else ""


def extract_article_record(seed: dict[str, Any], html: str) -> dict[str, Any]:
    soup = BeautifulSoup(html, "lxml")
    title_tag = soup.find("h1") or soup.find("title")
    title = clean_text(title_tag.get_text(" ", strip=True)) if title_tag else seed["url"]
    description = meta_content(soup, "description") or meta_content(soup, "og:description")

    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    content = clean_text(" ".join(node.get_text(" ", strip=True) for node in soup.find_all(["h1", "h2", "h3", "p", "li"])))

    links = []
    for tag in soup.find_all("a", href=True):
        text = clean_text(tag.get_text(" ", strip=True))
        href = urljoin(seed["url"], tag["href"])
        if text and any(keyword in href for keyword in ARTICLE_KEYWORDS):
            links.append({"title": text, "url": href})

    return {
        "article_id": stable_id(seed["url"]),
        "source_url": seed["url"],
        "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
        "source": seed.get("source", ""),
        "city": seed.get("city", ""),
        "province": seed.get("province", ""),
        "title": title,
        "description": description,
        "content": content,
        "article_links": links[:50],
        "tags": [],
        "images": [],
        "embedding_text": clean_text(f"{title}. {description}. {content}"),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--insecure", action="store_true", help="Disable SSL verification.")
    args = parser.parse_args()
    if args.insecure:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    seeds = json.loads(URL_FILE.read_text(encoding="utf-8"))
    records = []
    for seed in seeds:
        print(f"Crawling article/page: {seed['url']}")
        try:
            response = requests.get(seed["url"], headers=HEADERS, timeout=30, verify=not args.insecure)
            response.raise_for_status()
            records.append(extract_article_record(seed, response.text))
        except Exception as exc:
            records.append(
                {
                    "article_id": stable_id(seed["url"]),
                    "source_url": seed["url"],
                    "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
                    "source": seed.get("source", ""),
                    "title": "",
                    "content": "",
                    "error": str(exc),
                }
            )

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(records)} records to {OUT_FILE}")


if __name__ == "__main__":
    main()

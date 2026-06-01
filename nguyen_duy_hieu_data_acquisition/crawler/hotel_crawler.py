from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

import requests
import urllib3
from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
URL_FILE = ROOT / "config" / "sample_urls.json"
OUT_FILE = ROOT / "data" / "raw" / "hotels_raw.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9,vi;q=0.8",
}


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def stable_id(url: str) -> str:
    return hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]


def meta_content(soup: BeautifulSoup, key: str) -> str:
    tag = soup.find("meta", attrs={"name": key}) or soup.find("meta", attrs={"property": key})
    return clean_text(tag.get("content", "")) if tag else ""


def page_text(soup: BeautifulSoup) -> str:
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    parts = [node.get_text(" ", strip=True) for node in soup.find_all(["h1", "h2", "h3", "p", "li"])]
    return clean_text(" ".join(parts))


def extract_list_by_keywords(text: str, keywords: list[str]) -> list[str]:
    found = []
    lowered = text.lower()
    for keyword in keywords:
        if keyword.lower() in lowered:
            found.append(keyword)
    return found


def crawl_hotel(seed: dict[str, Any], verify_ssl: bool) -> dict[str, Any]:
    response = requests.get(seed["url"], headers=HEADERS, timeout=30, verify=verify_ssl)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")

    title = clean_text((soup.find("h1") or soup.find("title")).get_text(" ", strip=True))
    description = meta_content(soup, "description") or meta_content(soup, "og:description")
    text = page_text(soup)
    combined = clean_text(f"{description} {text}")

    amenities = extract_list_by_keywords(
        combined,
        [
            "Private Beach",
            "Swimming Pool",
            "Spa",
            "Gym",
            "Restaurant",
            "Kids Club",
            "Free Wi-Fi",
            "Airport Transfer",
            "Bar",
            "Breakfast",
        ],
    )

    return {
        "hotel_id": stable_id(seed["url"]),
        "source_url": seed["url"],
        "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
        "city": seed.get("city", ""),
        "name": title,
        "star_rating": None,
        "property_type": "hotel",
        "check_in_time": None,
        "check_out_time": None,
        "address": None,
        "district": None,
        "province": seed.get("province", ""),
        "latitude": None,
        "longitude": None,
        "nearby_pois": [],
        "description": combined,
        "highlights": [],
        "suitable_for": [],
        "view_types": [],
        "tags": amenities,
        "location_tags": [],
        "amenities_general": amenities,
        "amenities_leisure": [],
        "amenities_dining": [],
        "rooms": [],
        "rating_overall": None,
        "rating_count": None,
        "rating_breakdown": {},
        "reviews": [],
        "images": [],
        "embedding_text": clean_text(f"{title}. {combined}"),
    }


def load_hotel_seeds() -> list[dict[str, Any]]:
    seeds = json.loads(URL_FILE.read_text(encoding="utf-8"))
    return [seed for seed in seeds if seed.get("type") == "hotel"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--insecure", action="store_true", help="Disable SSL verification.")
    args = parser.parse_args()
    if args.insecure:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    records = []
    for seed in load_hotel_seeds():
        print(f"Crawling hotel: {seed['url']}")
        try:
            records.append(crawl_hotel(seed, verify_ssl=not args.insecure))
        except Exception as exc:
            records.append(
                {
                    "hotel_id": stable_id(seed["url"]),
                    "source_url": seed["url"],
                    "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
                    "city": seed.get("city", ""),
                    "name": "",
                    "property_type": "hotel",
                    "error": str(exc),
                }
            )

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(records)} records to {OUT_FILE}")


if __name__ == "__main__":
    main()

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
OUT_FILE = ROOT / "data" / "raw" / "faq_raw.json"

HEADERS = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9,vi;q=0.8"}


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def stable_id(*parts: str) -> str:
    return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:12]


def extract_faqs(soup: BeautifulSoup, url: str, seed: dict[str, Any]) -> list[dict[str, Any]]:
    records = []
    question_pattern = re.compile(r"\\?$|^(what|where|when|how|can|is|are|do|does|which)", re.I)
    candidates = soup.find_all(["h2", "h3", "h4", "button", "summary"])

    for candidate in candidates:
        question = clean_text(candidate.get_text(" ", strip=True))
        if len(question) < 8 or not question_pattern.search(question):
            continue

        answer_parts = []
        for sibling in candidate.find_next_siblings(limit=3):
            if sibling.name in {"h2", "h3", "h4", "button", "summary"}:
                break
            text = clean_text(sibling.get_text(" ", strip=True))
            if text:
                answer_parts.append(text)

        answer = clean_text(" ".join(answer_parts))
        if not answer:
            continue

        records.append(
            {
                "faq_id": stable_id(url, question),
                "source_url": url,
                "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
                "source": seed.get("source", ""),
                "city": seed.get("city", ""),
                "province": seed.get("province", ""),
                "question": question,
                "answer": answer,
                "embedding_text": clean_text(f"Question: {question} Answer: {answer}"),
            }
        )

    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--insecure", action="store_true", help="Disable SSL verification.")
    args = parser.parse_args()
    if args.insecure:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    seeds = json.loads(URL_FILE.read_text(encoding="utf-8"))
    records = []
    for seed in seeds:
        print(f"Crawling FAQ candidates: {seed['url']}")
        try:
            response = requests.get(seed["url"], headers=HEADERS, timeout=30, verify=not args.insecure)
            response.raise_for_status()
            records.extend(extract_faqs(BeautifulSoup(response.text, "lxml"), seed["url"], seed))
        except Exception as exc:
            records.append(
                {
                    "faq_id": stable_id(seed["url"], "error"),
                    "source_url": seed["url"],
                    "crawled_at": datetime.now().replace(microsecond=0).isoformat(),
                    "source": seed.get("source", ""),
                    "question": "",
                    "answer": "",
                    "error": str(exc),
                }
            )

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(records)} records to {OUT_FILE}")


if __name__ == "__main__":
    main()

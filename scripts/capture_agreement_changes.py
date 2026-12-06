#!/usr/bin/env python3
"""Record explicit RM references in GCA's monthly agreement changes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from capture_framework_catalogue import GCA, RM, get

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = re.compile(r"/news/(?:changes-to-(?:our|ccs)-agreements|(?:our|ccs)-agreements-updates)[^/]*")
REFERENCE = re.compile(rf"^({RM.pattern})(?![\w.])\s*(?:[-–—:]\s*)?(.+)$", re.I)


def fetch(url):
    try:
        page, receipt = get(url)
    except HTTPError as error:
        return None, {"url": url, "http_status": error.code}
    return BeautifulSoup(page, "html.parser"), receipt


def event_type(heading):
    label = heading.casefold()
    if "agreements" not in label or any(word in label for word in ("due", "expected", "upcoming", "months")):
        return None
    return next((event for event in ("awarded", "extended", "expired") if event in label), None)


def observations(page):
    facts = []
    event = None
    main = page.find("main")
    if main is None:
        return facts
    for item in main.find_all(["h2", "h3", "h4", "p", "li"]):
        text = " ".join(item.get_text(" ", strip=True).split())
        if item.name in {"h2", "h3", "h4"}:
            event = event_type(text)
            continue
        if item.name == "p" and item.find_parent("li") is not None:
            continue
        match = REFERENCE.fullmatch(text)
        if event and match:
            reference, title = match.groups()
            record = {"reference": reference, "title": title, "event": event}
            if record not in facts:
                facts.append(record)
    return facts


def capture():
    inventory = json.loads((ROOT / "research/inventory.json").read_text())
    indexes = [row["url"] for row in inventory["gca_process"]["archive_pages"]]
    index_receipts = []
    discoveries = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        for page, receipt in pool.map(fetch, indexes):
            index_receipts.append(receipt)
            if page is None:
                continue
            for anchor in page.select("main a[href]"):
                url = urlsplit(urljoin(receipt["url"], anchor["href"]))
                if url.hostname == urlsplit(GCA).hostname and ARTICLE.fullmatch(url.path):
                    discoveries.setdefault(GCA + url.path, receipt["url"])
        articles = []
        for page, receipt in pool.map(fetch, sorted(discoveries)):
            row = {"receipt": receipt, "discovered_at": discoveries[receipt["url"]], "observations": []}
            if page is not None:
                if publication := page.select_one("meta[property='article:published_time']"):
                    row["published"] = publication.get("content")
                row["observations"] = observations(page)
            articles.append(row)
    return {"schema": "gca-monthly-agreement-observations.v1", "archive_indexes": index_receipts, "articles": articles}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    capture_data = capture()
    args.output.write_text(json.dumps(capture_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

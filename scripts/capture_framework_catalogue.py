#!/usr/bin/env python3
"""Capture the public GCA search and pipeline metadata for an offline build."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from io import BytesIO
import json
from math import ceil
from pathlib import Path
import re
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zipfile import ZipFile

GCA = "https://www.gca.gov.uk"
SEARCH = GCA + "/agreements"
UPCOMING = SEARCH + "/upcoming"
SITEMAP = GCA + "/sitemap.xml"
CCS_2018 = "https://assets.publishing.service.gov.uk/media/5b150aba40f0b634a8cf7f63/Framework_Listing_4_June18.xlsx.ods"
RM = re.compile(r"RM\d+(?:\.\d+)*(?:L\d+|[IVX]+)?", re.I)
PAGE_SIZE = 20
ODS = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
PIPELINE_FIELDS = {
    "Reference number": "reference",
    "Commercial agreement title": "title",
    "Year": "year",
    "Business area": "pillar",
    "Category": "category",
    "Agreement type (Framework, Open Framework or Dynamic Market)": "type",
    "Commercial strategy": "strategy",
    "Existing contract reference number": "predecessor_reference",
    "Estimated procurement start date": "estimated_procurement_start",
    "Estimated contract commencement date": "estimated_commencement",
    "Procurement Act 2023Y/N": "pa2023",
    "Planned procurement sourcing route (anticipated)": "anticipated_procedure",
    "Anticipated main cat CPV code": "anticipated_cpv",
}
API_FIELDS = (
    "rm_number", "title", "status", "regulation_type", "regulation", "pillar", "category",
    "start_date", "end_date", "expected_live_date", "expected_award_date",
    "tenders_open_date", "tenders_close_date",
)


def get(url):
    request = Request(url, headers={"User-Agent": "GCA OKF public catalogue metadata research"})
    with urlopen(request, timeout=25) as response:
        final = urlsplit(response.url)
        if final.scheme != "https" or final.hostname != urlsplit(url).hostname:
            raise ValueError(f"Unexpected source redirect for {url}")
        body = response.read(6_000_001)
        if response.status != 200 or len(body) > 6_000_000:
            raise ValueError(f"Unexpected response for {url}")
    observed_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    return body, {"url": url, "final_url": response.url, "http_status": 200, "bytes": len(body),
                  "sha256": sha256(body).hexdigest(), "observed_at": observed_at}


def search_page(status, page):
    query = urlencode({"status[]": status, "per_page": PAGE_SIZE, "page": page})
    data, receipt = get(GCA + "/api/frameworks?" + query)
    result = json.loads(data)
    if result["meta"]["page"] != page or result["meta"]["limit"] != PAGE_SIZE:
        raise ValueError(f"Unexpected paging for {status} page {page}")
    return result, receipt


def catalogue_status(status):
    first = search_page(status, 1)
    total = first[0]["meta"]["total_results"]
    with ThreadPoolExecutor(max_workers=3) as pool:
        pages = [first, *pool.map(lambda page: search_page(status, page), range(2, ceil(total / PAGE_SIZE) + 1))]
    records = {}
    page_index = []
    for data, receipt in pages:
        items = data["results"]
        if data["meta"]["total_results"] != total or data["meta"]["results"] != len(items):
            raise ValueError(f"The {status} catalogue changed during capture")
        codes = []
        for row in items:
            reference = row["rm_number"]
            if not RM.fullmatch(reference) or not row["title"].strip() or row["published_status"] != "publish":
                raise ValueError(f"Unexpected published agreement identity: {reference!r}")
            code = reference.upper()
            if code in records:
                raise ValueError(f"Duplicate {status} catalogue reference: {code}")
            records[code] = {key: row[key] for key in API_FIELDS if row.get(key) not in (None, "")}
            records[code]["source"] = receipt["url"]
            records[code]["lots"] = [" ".join(lot["title"].split()) for lot in row["lots"] if lot.get("title", "").strip()]
            codes.append(code)
        page_index.append({"receipt": receipt, "codes": codes})
    if len(records) != total:
        raise ValueError(f"The {status} pages returned {len(records)} of {total} agreements")
    return records, {"reported_total": total, "pages": page_index}


def workbook_rows(data):
    with ZipFile(BytesIO(data)) as workbook:
        root = ElementTree.fromstring(workbook.read("content.xml"))
    sheet = next(root.iter(ODS + "table"))
    for row_number, row in enumerate(sheet.iter(ODS + "table-row"), 1):
        values = []
        for cell in row:
            if cell.tag in {ODS + "table-cell", ODS + "covered-table-cell"}:
                value = " ".join("".join(cell.itertext()).split())
                repeat = int(cell.get(ODS + "number-columns-repeated", 1))
                values.extend([value] * min(repeat, 64 - len(values)))
        yield row_number, values


def extract_rows(data, fields, identifier):
    columns = {}
    for row_number, values in workbook_rows(data):
        if identifier in values and set(fields) <= set(values):
            columns = {key: values.index(heading) for heading, key in fields.items()}
            continue
        if not columns or len(values) <= columns["title"] or not values[columns["title"]]:
            continue
        record = {key: values[index] for key, index in columns.items() if index < len(values) and values[index]}
        yield {"row": row_number, **record}


def pipeline_rows(data):
    records = list(extract_rows(data, PIPELINE_FIELDS, "Reference number"))
    for record in records:
        if record.get("reference") != "TBC" and not RM.fullmatch(record.get("reference", "")):
            raise ValueError(f"Unexpected pipeline agreement identity at row {record['row']}")
    if not records:
        raise ValueError("The pipeline workbook contains no identified agreement rows")
    return records


def capture():
    pages = {}
    records = {}
    for status in ("Live", "Expired", "Upcoming"):
        batch, pages[status] = catalogue_status(status)
        if records.keys() & batch.keys():
            raise ValueError("Public catalogue status groups overlap; reconcile the new source before admission")
        records.update(batch)

    current, current_receipt = get(SEARCH)
    taxonomy = re.search(rb"var allPillar\s*= JSON\.parse\('([^']+)'\)", current)
    if taxonomy is None:
        raise ValueError("The GCA search taxonomy could not be found")
    taxonomy = json.loads(json.loads('"' + taxonomy[1].decode() + '"'))
    upcoming, upcoming_receipt = get(UPCOMING)
    link = re.search(rb"https://assets\.gca\.gov\.uk/[^\s<>\"']+\.ods", upcoming)
    if link is None:
        raise ValueError("The GCA upcoming page has no pipeline workbook")
    workbook, workbook_receipt = get(link[0].decode())
    legacy, legacy_receipt = get(CCS_2018)
    legacy_fields = {"Agreement reference": "reference", "Agreement name": "title", "Category": "category",
                     "Framework link": "original_url", "Expiry Date": "listed_expiry"}
    legacy_rows = list(extract_rows(legacy, legacy_fields, "Agreement reference"))
    if not legacy_rows:
        raise ValueError("The CCS workbook contains no identified agreement rows")
    sitemap, sitemap_receipt = get(SITEMAP)
    sitemap_routes = {}
    for loc in ElementTree.fromstring(sitemap).findall(".//{*}loc"):
        path = urlsplit(loc.text).path
        reference = path.removeprefix("/agreements/")
        if path.startswith("/agreements/") and RM.fullmatch(reference):
            sitemap_routes[reference.upper()] = loc.text

    unmatched = sorted(sitemap_routes.keys() - records.keys())
    if unmatched:
        raise ValueError(f"Inspect agreement sitemap entries absent from search before admission: {unmatched}")
    return {"schema": "gca-framework-catalogue-evidence.v1", "catalogue_search": current_receipt,
            "upcoming_page": upcoming_receipt, "pipeline_workbook": workbook_receipt,
            "sitemap": {"receipt": sitemap_receipt, "agreement_routes": sitemap_routes},
            "taxonomy": taxonomy, "status_groups": pages, "agreements": records,
            "pipeline": pipeline_rows(workbook), "legacy_ccs": {"receipt": legacy_receipt, "rows": legacy_rows}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination for the dated evidence JSON")
    args = parser.parse_args()
    result = capture()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Captured {len(result['agreements'])} indexed agreements and {len(result['pipeline'])} pipeline rows")


if __name__ == "__main__":
    main()

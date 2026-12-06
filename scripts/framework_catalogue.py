"""Reconcile dated framework evidence and apply the controlled facet profile."""

from collections import Counter
import re


FRAMEWORK_TYPES = {
    "open-framework", "closed-framework", "pcr2015-framework", "pcr2006-framework",
    "framework-planned-type-unstated", "framework-subtype-unstated", "historical-framework",
}


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")


def add_supplement(rows, evidence, key, record):
    row = rows.setdefault(key, {})
    if evidence in row:
        raise ValueError(f"Duplicate {evidence} for catalogue identity {key}")
    row[evidence] = record


def validate_search(capture):
    codes = []
    receipts = {}
    for status, group in capture["status_groups"].items():
        group_codes = [code for page in group["pages"] for code in page["codes"]]
        if len(group_codes) != group["reported_total"]:
            raise ValueError(f"Incomplete publisher page set for {status}")
        codes.extend(group_codes)
        for page in group["pages"]:
            receipt = page["receipt"]
            receipts[receipt["url"]] = receipt
            if any(capture["agreements"][code]["source"] != receipt["url"] for code in page["codes"]):
                raise ValueError(f"Agreement source membership does not match {receipt['url']}")
    if len(codes) != len(set(codes)) or set(codes) != capture["agreements"].keys():
        raise ValueError("Search pages and reconciled publisher identities do not match")
    return receipts


def reconcile(capture, profile, reviewed, historical, monthly):
    if capture["schema"] != "gca-framework-catalogue-evidence.v1" or profile["schema"] != "gca-framework-facet-profile.v1":
        raise ValueError("Unknown framework evidence or facet profile")
    if monthly["schema"] != "gca-monthly-agreement-observations.v1":
        raise ValueError("Unknown monthly agreement observations")
    receipts = validate_search(capture)
    rows = {code: {"search": entry} for code, entry in capture["agreements"].items()}
    for entry in capture["pipeline"]:
        key = entry["reference"].upper()
        if key == "TBC":
            key = f"pipeline-{slug(entry['year'])}-{slug(entry['title'])}"
        add_supplement(rows, "pipeline", key, entry)
    for entry in capture["legacy_ccs"]["rows"]:
        add_supplement(rows, "legacy", entry["reference"].upper(), entry)
    for key, proof in historical["agreements"].items():
        if key not in rows or "legacy" not in rows[key] or "search" in rows[key]:
            raise ValueError(f"Historical proof needs a legacy-only agreement: {key}")
        add_supplement(rows, "historical_proof", key, proof)
    for page in monthly["articles"]:
        for fact in page["observations"]:
            key = fact["reference"].upper()
            row = rows.setdefault(key, {})
            row.setdefault("events", []).append({**fact, "receipt": page["receipt"]})
    for key, proof in historical["supplementary_agreements"].items():
        add_supplement(rows, "supplement", key, proof)

    values = {name: dict(labels) for name, labels in profile["values"].items()}
    for dimension in ("pillar", "category"):
        values[dimension] = {"not-stated": "Not stated"}
    category_parents = {}

    def vocabulary_value(dimension, native):
        if not native:
            return "not-stated"
        label = profile["publisher_aliases"][dimension].get(native, native)
        term = slug(label)
        if values[dimension].setdefault(term, label) != label:
            raise ValueError(f"Catalogue labels collide in {dimension}: {native}")
        return term

    for pillar in capture["taxonomy"]:
        parent = vocabulary_value("pillar", pillar["name"])
        for category in pillar["categories"]:
            child = vocabulary_value("category", category["name"])
            category_parents[child] = parent

    result = {}
    sitemap = capture["sitemap"]["agreement_routes"]
    for key, layers in sorted(rows.items()):
        search = layers.get("search", {})
        pipeline = layers.get("pipeline", {})
        legacy = layers.get("legacy", {})
        supplement = layers.get("supplement", {})
        events = layers.get("events", [])
        title = (search or pipeline or legacy or supplement or events[0])["title"]
        instrument = profile["type_labels"][search["regulation_type"]] if search else "instrument-unclassified"
        if instrument == "instrument-unclassified" and pipeline:
            instrument = profile["workbook_type_labels"][pipeline["type"]]
        if instrument == "instrument-unclassified" and legacy and re.search(r"\b(?:dynamic purchasing system|DPS)\b", legacy["title"], re.I):
            instrument = "dynamic-purchasing-system"
        if instrument == "instrument-unclassified" and "historical_proof" in layers:
            instrument = "historical-framework"
        if instrument == "instrument-unclassified" and supplement:
            instrument = supplement["instrument"]
        lifecycle = (profile["status_labels"][search["status"]] if search else
                     "workbook-only" if pipeline else supplement.get("lifecycle", "historical"))
        if lifecycle == "historical" and any(event["event"] == "expired" for event in events):
            lifecycle = "reported-expired"
        regime = profile["regime_labels"].get(search.get("regulation"), "regime-unstated")
        if regime == "regime-unstated" and pipeline.get("pa2023") == "Y":
            regime = "procurement-act-2023"
        if regime == "regime-unstated" and supplement:
            regime = supplement.get("regime", regime)
        pillar = vocabulary_value("pillar", (search or pipeline).get("pillar"))
        category = vocabulary_value("category", (search or pipeline).get("category"))
        if search and category != "not-stated" and category not in category_parents and pillar != "not-stated":
            category_parents[category] = pillar

        evidence = []
        source_records = {}
        if search:
            evidence.append("gca-search")
            source_records["catalogue"] = receipts[search["source"]]
        if key in sitemap:
            evidence.append("gca-agreement-page")
            source_records["sitemap"] = capture["sitemap"]["receipt"]
        if pipeline:
            evidence.append("gca-pipeline")
            source_records["pipeline"] = capture["pipeline_workbook"]
        if legacy:
            evidence.append("legacy-ccs")
            source_records["legacy"] = capture["legacy_ccs"]["receipt"]
        if proof := layers.get("historical_proof"):
            evidence.append("corroborated-historical-type")
            source_records["historical-proof"] = proof
        if supplement:
            evidence.append("delivery-partner" if "lifecycle" in supplement else "corroborated-historical-type")
            source_records["supplement"] = supplement
            if url := supplement.get("portfolio"):
                source_records["partner-portfolio"] = {"url": url, "publisher": supplement["publisher"]}
        if events:
            evidence.append("gca-monthly-changes")
            for index, receipt in enumerate({event["receipt"]["url"]: event["receipt"] for event in events}.values(), 1):
                source_records[f"change-{index}"] = receipt
        if key in reviewed:
            evidence.append("reviewed-documents")
        facets = {
            "lifecycle": lifecycle, "instrument": instrument, "regime": regime,
            "pillar": pillar, "category": category,
            "admission_model": profile["admission_models"].get(instrument, "admission-unstated"),
            "evidence": evidence,
        }
        kind = "frameworks" if instrument in FRAMEWORK_TYPES else "agreements"
        result[key] = {**layers, "reference": key, "title": title, "facets": facets, "source_records": source_records,
                       "route": f"{kind}/{key.lower()}.md", "public_agreement_url": sitemap.get(key)}
    return result, values, category_parents


def facet_counts(rows):
    counts = {}
    for item in rows:
        for dimension, value in item["facets"].items():
            counts.setdefault(dimension, Counter()).update(value if isinstance(value, list) else [value])
    return counts

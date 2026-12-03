#!/usr/bin/env python3
"""Materialise the dated Markdown inventory from the recorded research inputs."""

import argparse
from datetime import date
from io import StringIO
import json
from pathlib import Path
from posixpath import relpath
import re
from urllib.parse import urlsplit

from ruamel.yaml import YAML

from framework_catalogue import facet_counts, reconcile

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
SOURCE = ROOT / "source"
GCA = "https://www.gca.gov.uk"
PATHWAY = "https://www.procurementpathway.civilservice.gov.uk"
GOV_GUIDANCE = "https://www.gov.uk/government/collections/procurement-act-2023-guidance-documents"
RIGHTS = {
    "gca": GCA + "/terms-and-conditions",
    "gov": "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
}
STAGES = ("plan", "define", "procure", "manage")
FRAMEWORK_CAPTURE = "framework-catalogue-2026-12-03.json"
FIELD_LABELS = {
    "rm_number": "Agreement reference", "status": "Catalogue status", "regulation_type": "Agreement type",
    "regulation": "Regulation label", "pillar": "Pillar", "category": "Category", "start_date": "Catalogue start date",
    "end_date": "Catalogue end date", "expected_live_date": "API expected live date",
    "expected_award_date": "Expected award date", "tenders_open_date": "Tenders open date",
    "tenders_close_date": "Tenders close date",
}
PIPELINE_LABELS = {
    "reference": "Published pipeline reference", "year": "Financial year", "type": "Planned agreement type",
    "pillar": "Business area", "category": "Pipeline category", "strategy": "Commercial strategy",
    "predecessor_reference": "Existing agreement reference", "estimated_procurement_start": "Estimated procurement start",
    "estimated_commencement": "Estimated contract commencement", "pa2023": "Procurement Act 2023 (Y/N)",
    "anticipated_procedure": "Anticipated procurement procedure", "anticipated_cpv": "Anticipated CPV code as published",
}
yaml = YAML(typ="safe", pure=True)
yaml.default_flow_style = False
yaml.width = 96


def load_yaml(name):
    return yaml.load((RESEARCH / name).read_text())


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def link(label, url):
    title = str(label).replace("[", "&#91;").replace("]", "&#93;")
    return f"[{title}](<{url}>)"


def footnote(identifier, url):
    return f"[^{identifier}]: <{url}>"


def core_source(reference, url, publisher, timestamp=None, digest=None, rights=None):
    record = {"id": reference, "resource": url, "author": publisher}
    if timestamp:
        record["x-gca-observed-at"] = timestamp
    if digest:
        record["x-gca-response-sha256"] = digest
    if rights:
        record["x-gca-rights"] = rights
    return record


def display_date(value):
    return date.fromisoformat(value).strftime("%-d %B %Y")


def table_row(label, value):
    text = str(value)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        text = display_date(text)
    return f"| {label} | {text.replace('|', '&#124;')} |\n"


def catalogue_metadata(item):
    current = item.get("search", {})
    pipeline = item.get("pipeline", {})
    legacy = item.get("legacy", {})
    data = {"agreement_id": current.get("rm_number") or pipeline.get("reference") or legacy.get("reference") or item["reference"]}
    if data["agreement_id"] == "TBC":
        data.pop("agreement_id")
    for source, key in (("start_date", "catalogue_start"), ("end_date", "catalogue_end"),
                        ("regulation", "regime_label"), ("regulation_type", "agreement_type")):
        if source in current:
            data[key] = current[source]
    if current:
        data["gca_catalogue"] = {key: current[key] for key in FIELD_LABELS if key in current}
        data["catalogue_lot_titles"] = current["lots"]
    if pipeline:
        data["planning_workbook"] = pipeline
    if legacy:
        data["historical_workbook"] = legacy
    if supplement := item.get("supplement"):
        data["supplementary_source"] = {key: value for key, value in supplement.items() if key != "note"}
    if events := item.get("events"):
        data["monthly_changes"] = [{"event": event["event"], "source": event["receipt"]["url"]} for event in events]
    return data


def load_inputs():
    inventory = json.loads((RESEARCH / "inventory.json").read_text())
    return inventory, load_yaml("vocabulary.yaml"), load_yaml("process.yaml")["records"]


def materialise():
    inventory, vocabulary, process = load_inputs()
    background = load_yaml("background.yaml")["records"]
    framework_notes = load_yaml("framework-notes.yaml")
    gca_notes = load_yaml("gca-guidance-notes.yaml")
    facet_profile = load_yaml("framework-facets.yaml")
    framework_capture = json.loads((RESEARCH / FRAMEWORK_CAPTURE).read_text())
    monthly_capture = json.loads((RESEARCH / "agreement-changes-2026-12-03.json").read_text())
    agreements, facet_labels, category_parents = reconcile(framework_capture, facet_profile, framework_notes,
                                                          load_yaml("legacy-framework-evidence.yaml"), monthly_capture)
    observed_at = inventory["observation_end"]
    receipts = inventory["receipts"]
    files = {}

    def evidence(identifier, url, publisher, capture_url=None):
        receipt = receipts.get(capture_url or url, {})
        host = urlsplit(url).hostname or ""
        rights = RIGHTS["gca"] if host.endswith(".gca.gov.uk") else RIGHTS["gov"]
        if host not in {"www.gca.gov.uk", "fleetportal.gca.gov.uk", "www.gov.uk",
                        "www.legislation.gov.uk", "www.procurementpathway.civilservice.gov.uk",
                        "www.find-tender.service.gov.uk"}:
            rights = None
        return core_source(identifier, url, publisher, receipt.get("observed_at"),
                           receipt.get("sha256"), rights)

    def named_source(alias):
        url = vocabulary["sources"][alias]
        host = urlsplit(url).hostname
        names = {
            "www.gca.gov.uk": "Government Commercial Agency",
            "www.legislation.gov.uk": "legislation.gov.uk",
            "www.gov.uk": "Cabinet Office",
            "www.procurementpathway.civilservice.gov.uk": "Government Commercial Function",
            "standard.open-contracting.org": "Open Contracting Partnership",
            "single-market-economy.ec.europa.eu": "European Commission",
        }
        return evidence(alias, url, names[host])

    def relation(predicate, target, evidence_id):
        return {"predicate": predicate, "target": target + ".md", "evidence": evidence_id}

    def record(path, title, kind, description, body, sources, tags=(), related=(), data=None,
               resource=None, facets=None, at=None):
        if path in files:
            raise ValueError(f"Source concept collision: {path}")
        metadata = {"type": kind, "title": title, "description": description,
                    "tags": list(tags), "status": "draft",
                    "generated": {"by": "GCA procurement OKF producer", "at": at or observed_at},
                    "sources": sources, "x-gca-language": "en-GB"}
        if resource:
            metadata["resource"] = resource
        if related:
            metadata["x-gca-relationships"] = list(related)
        if data:
            metadata["x-gca-record"] = data
        if facets:
            metadata["x-gca-facets"] = facets
        buffer = StringIO()
        yaml.dump(metadata, buffer)
        metadata_text = "\n".join(line.rstrip() for line in buffer.getvalue().splitlines())
        files[path] = f"---\n{metadata_text}\n---\n\n# {title}\n\n{body.strip()}\n"

    def index(path, title, rows):
        files[path] = f"# {title}\n\n" + "\n".join(f"- {link(label, relative)}" for label, relative in rows) + "\n"

    def catalogue_sources(item):
        sources = []
        for name, receipt in item["source_records"].items():
            default_publisher = "Crown Commercial Service" if name == "legacy" else "Government Commercial Agency"
            rights = RIGHTS["gov"] if name == "legacy" else RIGHTS["gca"] if "sha256" in receipt else None
            sources.append(core_source(name, receipt["url"], receipt.get("publisher", default_publisher),
                                       receipt.get("observed_at"), receipt.get("sha256"), rights))
        return sources

    def labelled_facets(facets):
        def term(dimension, key):
            return {"id": key, "label": facet_labels[dimension][key]}

        return {dimension: [term(dimension, key) for key in value] if isinstance(value, list) else term(dimension, value)
                for dimension, value in facets.items()}

    def facet_tags(facets):
        return list(dict.fromkeys(label["label"] for dimension, label in labelled_facets(facets).items()
                                  if dimension != "evidence"))

    def agreement_evidence_body(item):
        body = "\n"
        search = item.get("search", {})
        pipeline = item.get("pipeline", {})
        legacy = item.get("legacy", {})
        if search:
            body += "\n## GCA catalogue metadata\n\nFields supplied by the agreement search. [^catalogue]\n\n"
            if url := item["public_agreement_url"]:
                body += link("Open the GCA agreement page", url) + " [^sitemap]\n\n"
            body += "| Field | Published value |\n| --- | --- |\n"
            body += "".join(table_row(label, search[key]) for key, label in FIELD_LABELS.items() if key in search)
            if search["lots"]:
                body += "\n### Published lot titles\n\n" + "\n".join(f"- {title}" for title in search["lots"]) + "\n"
        if pipeline:
            body += f"\n## GCA pipeline workbook\n\nPlanning information from workbook row {pipeline['row']}. [^pipeline]\n\n"
            body += "| Field | Published planning value |\n| --- | --- |\n"
            body += "".join(table_row(label, pipeline[key]) for key, label in PIPELINE_LABELS.items() if key in pipeline)
        if legacy:
            body += f"\n## Crown Commercial Service listing\n\nThe 4 June 2018 snapshot lists this agreement at row {legacy['row']}. [^legacy]\n\n"
            body += "| Field | Published historical value |\n| --- | --- |\n"
            body += "".join(table_row(label, legacy[key]) for key, label in (
                ("Reference", "reference"), ("Category", "category"), ("Listed expiry", "listed_expiry"),
                ("Original locator", "original_url")) if key in legacy)
        if proof := item.get("historical_proof"):
            body += "\n" + proof["note"] + " [^historical-proof]\n"
        if supplement := item.get("supplement"):
            body += "\n## Corroborating publication\n\n" + supplement["note"] + " [^supplement]"
            body += " [^partner-portfolio]" if "portfolio" in supplement else ""
            body += "\n"
            for key, label in (("partner_start", "Partner's published start"), ("partner_end", "Partner's published end")):
                if key in supplement:
                    body += f"\n- {label} · {display_date(supplement[key])}\n"
        if events := item.get("events"):
            body += "\n## Monthly GCA change reports\n\n"
            source_ids = {receipt["url"]: key for key, receipt in item["source_records"].items() if key.startswith("change-")}
            for event in events:
                source_id = source_ids[event["receipt"]["url"]]
                body += f"- {event['event'].capitalize()} in the publisher's change report. [^{source_id}]\n"
        return body + "\n"

    for name, (label, group, definition, alias) in vocabulary["terms"].items():
        source = named_source(alias)
        record(f"terms/{name}.md", label, "Controlled term", definition,
               f"{definition} [^{alias}]\n\n" + footnote(alias, source["resource"]),
               [source], [group], data={"term_group": group})
    index("terms/index.md", "Controlled procurement vocabulary",
          ((item[0], name + ".md") for name, item in vocabulary["terms"].items()))

    process_rows = []
    for name, item in process.items():
        stage = item["stage"]
        related = [relation("usesTerm", "terms/" + stage, item["sources"][0])]
        if item.get("next"):
            related.append(relation("feedsInto", "process/" + item["next"], item["sources"][0]))
        for term in item.get("terms", []):
            related.append(relation("usesTerm", "terms/" + term, item["sources"][0]))
        references = [named_source(key) for key in item["sources"]]
        refs = " ".join(f"[^{src['id']}]" for src in references)
        definitions = "\n".join(footnote(src["id"], src["resource"]) for src in references)
        body = item["body"] + "\n" + refs + "\n"
        if item.get("next"):
            successor = item["next"]
            body += f"\nNext stage · {link(process[successor]['title'], successor+'.md')}\n"
        if stage in STAGES:
            body += f"\n{link('Cabinet Office guidance for this stage', '../guidance/cabinet-office/'+stage+'/index.md')}\n"
        record("process/" + name + ".md", item["title"], "Procurement process",
               item["description"], body + "\n" + definitions, references, [stage], related)
        process_rows.append((item["title"], name + ".md"))
    index("process/index.md", "The procurement process", process_rows)

    phase_index = {}
    for stage, family in inventory["cabinet_office"].items():
        rows = []
        for item in family["documents"]:
            attachment = next(doc for doc in item["editions"] if doc["attachment_type"] == "html")
            url = attachment["url"]
            filename = urlsplit(url).path.rsplit("/",1)[1].removesuffix("-html") + ".md"
            refs = [
                evidence("guidance", url, "Cabinet Office", item.get("api")),
                evidence("phase-index", family["index_url"], "Cabinet Office", family["api_url"]),
            ]
            body = f"Cabinet Office guidance listed in the {stage} phase. [^guidance] [^phase-index]\n\n"
            body += "## Published formats\n\n" + "\n".join(
                f"- {link(edition['title'], edition['url'])}" for edition in item["editions"])
            if item.get("headings"):
                body += "\n\n## Topics in the HTML guidance\n\n" + "\n".join(
                    f"- {heading}" for heading in item["headings"])
            body += "\n\n" + footnote("guidance", url) + "\n"
            body += footnote("phase-index", family["index_url"])
            record(f"guidance/cabinet-office/{stage}/{filename}", item["title"], "Cabinet Office guidance",
                   f"Procurement Act 2023 guidance in the {stage} phase.", body, refs, [stage],
                   [relation("guidanceFor", "process/" + stage, "phase-index")],
                   {"access": item.get("access"), "content_id": item.get("content_id"), "formats": item["editions"],
                    "publisher_updated_at": item.get("last_updated")}, url)
            rows.append((item["title"], filename))
        index(f"guidance/cabinet-office/{stage}/index.md", f"Cabinet Office guidance for {stage}", rows)
        phase_index[stage] = (f"{stage.title()} guidance", stage + "/index.md")
    index("guidance/cabinet-office/index.md", "Procurement Act 2023 technical guidance",
          [phase_index[stage] for stage in STAGES])

    activity_ids = {}
    activities = inventory["pathway"]["activities"]
    for resource, activity in activities.items():
        stage = activity["stage"]
        activity_id = urlsplit(resource).path.strip("/").rsplit("/", 1)[1]
        activity_ids[resource] = activity_id
        refs = [evidence("activity", resource, "Government Commercial Function"),
                evidence("lifecycle", PATHWAY + "/lifecycle/", "Government Commercial Function")]
        body = f"The Procurement Pathway places this activity in {stage}. Its activity page links {activity['document_links']} document routes. [^activity]\n\n"
        body += footnote("activity", resource)
        record(f"pathway/activities/{activity_id}.md", activity["title"], "Lifecycle activity",
               f"An activity in the Procurement Pathway's {stage} stage.", body, refs, [stage],
               [relation("partOfStage", "process/" + stage, "lifecycle")], resource=resource)
    index("pathway/activities/index.md", "Procurement Pathway activities",
          ((activities[url]["title"], activity_ids[url]+".md") for url in activities))

    pathway_indices = {}
    for stable_id, item in inventory["pathway"]["documents"].items():
        category, identifier = stable_id.split("/")
        routes = item["routes"]
        refs = [evidence(f"route-{ix}", route["activity_url"], "Government Commercial Function")
                for ix, route in enumerate(routes, start=1)]
        related = [relation("guidanceFor", "pathway/activities/" + activity_ids[route["activity_url"]], refs[ix]["id"])
                   for ix, route in enumerate(routes)]
        stages = sorted({route["stage"] for route in routes})
        body = "Public Procurement Pathway catalogue entry with links for each listed activity.\n\n"
        body += "\n".join(f"- {link(activities[route['activity_url']]['title'], route['url'])} [^{refs[ix]['id']}]"
                          for ix, route in enumerate(routes))
        body += "\n\n" + "\n".join(footnote(src["id"], src["resource"]) for src in refs)
        label = item["title"].removesuffix(" (opens in new tab)")
        record(f"pathway/{category}/{identifier}.md", label, "Procurement Pathway document",
               "An entry in the Government Commercial Function's Procurement Pathway.",
               body, refs, [category, *stages], related,
               {"category": category, "activity_routes": routes, "access": "publisher-index-only"}, routes[0]["url"])
        pathway_indices.setdefault(category, []).append((label, identifier+".md"))
    for category, rows in pathway_indices.items():
        index(f"pathway/{category}/index.md", "Procurement Pathway " + category.replace("-", " "),
              sorted(rows, key=lambda row:row[0].casefold()))
    index("pathway/index.md", "Procurement Pathway document catalogue",
          [("Lifecycle activities", "activities/index.md"), *( (i.replace("-", " ").title(), f"{i}/index.md")
             for i in sorted(pathway_indices))])

    gca_rows = []
    gca = inventory["gca_process"]
    for url, entry in gca["pages"].items():
        name = slug(urlsplit(url).path) + ".md"
        evidence_anchor = GCA + ("/news" if "/news/" in url else "/sitemap.xml")
        note = gca_notes.get(urlsplit(url).path)
        related = []
        if note:
            entry = {**entry, "title": note["title"], "access": "publisher-content-reviewed",
                     "stage": note["stage"], "source_review": "Reviewed public publisher page"}
            summary = note["description"]
            body = f"{note['note']} [^page]\n\n"
            related.append(relation("guidanceFor", "process/" + note["stage"], "page"))
        else:
            summary = "GCA publication located in its public site inventory." if entry.get("access") != "content-observed" else "GCA guidance or background page inspected for this snapshot."
            body = f"{summary} Follow the publisher link for the complete material. [^page]\n\n"
        if entry.get("headings"):
            body += "## Selected headings\n\n" + "\n".join(f"- {heading}" for heading in entry["headings"]) + "\n\n"
        body += footnote("page", url) + "\n"
        refs = [evidence("page", url, "Government Commercial Agency"),
                evidence("discovery", evidence_anchor, "Government Commercial Agency")]
        record("guidance/gca/" + name, entry["title"], entry["family"], summary, body, refs,
               [entry["family"], *([entry["stage"]] if note else [])], related, data=entry, resource=url)
        gca_rows.append((entry["title"], name))
    index("guidance/gca/index.md", "GCA buyer, supplier and background guidance",
          sorted(gca_rows, key=lambda row:row[0].casefold()))

    for name, item in background.items():
        src = evidence("publication", item["url"], item["publisher"])
        record("background/"+name+".md", item["title"], item["type"], item["description"],
               f"{item['description']} [^publication]\n\n" + footnote("publication",item["url"]),
               [src], [item["type"]], resource=item["url"])
    index("background/index.md", "Legislation, standards, policy and governance",
          ((item["title"], name+".md") for name,item in background.items()))

    sample_rows = []
    for rank, code in enumerate(inventory["ranked_agreements"][:len(framework_notes)], start=1):
        entry = inventory["sample"][code]
        listing = inventory["agreements"][code]
        note = framework_notes[code]
        kind = entry["fields"]["Agreement type"]
        route = code.lower()
        primary = entry["url"]
        item = agreements[code]
        facets = item["facets"]
        refs = [evidence("agreement", primary, "Government Commercial Agency"),
                evidence("documents", primary+"#documents", "Government Commercial Agency", primary)]
        refs.extend(catalogue_sources(item))
        for slot, url in note.get("extra_sources", {}).items():
            refs.append(evidence(slot, url, "Government Commercial Agency"))
        related = [relation("usesTerm", "terms/" + slug(kind), "agreement"),
                   relation("usesTerm", "terms/procurement-act-2023", "agreement"),
                   relation("supportsRoute", "process/buy-under-framework", "documents")]
        body = f"{note['description']} [^agreement]\n\n"
        body += f"| Published field | Value |\n| --- | --- |\n| Agreement number | {code} |\n| Agreement type | {kind} |\n"
        body += f"| Regulation label | {listing['regulation']} |\n| Catalogue start date | {display_date(listing['start'])} |\n| Catalogue end date | {display_date(listing['end'])} |\n"
        if note.get("expected_buyer_go_live"):
            body += f"| Expected buyer go-live | {display_date(note['expected_buyer_go_live'])} |\n"
        body += "\n" + note["note"] + " [^agreement]" + "".join(f" [^{i}]" for i in note.get("extra_sources", {})) + "\n"
        for notice in note.get("notices", []):
            nid = notice["id"]
            key = "notice-" + nid
            src = evidence(key, notice["evidence"], "Find a Tender")
            refs.append(src)
            notice_page = "https://www.find-tender.service.gov.uk/Notice/" + nid
            notice_body = f"{notice['evidence_note']} [^{key}]\n\n"
            notice_body += f"- Published notice type · {notice['type']}\n- Notice identifier · `{notice['identifier']}`\n"
            notice_body += f"- Procurement identifier (OCID) · `{notice['ocid']}`\n- Published · {display_date(notice['published'])}\n\n"
            notice_body += footnote(key, notice["evidence"])
            record(f"notices/{nid}.md", f"{notice['label']} for {entry['title']}", "Procurement notice",
                   notice["label"] + " published on Find a Tender.", notice_body, [src],
                   [notice["type"], "plan"], [relation("evidencesStage", "process/plan", key)],
                   {k:v for k,v in notice.items() if k != "evidence_note"}, notice_page)
            related.append(relation("hasPublishedNotice", "notices/"+nid, key))
            body += f"\n{link(notice['label'], '../notices/'+nid+'.md')}\n"
        body += "\n## Agreement documents\n\n"
        for section in entry["document_index"]:
            body += f"### {section['topic']}\n\n" + "\n".join(
                f"- {link(label, url)}" for url, label in section["links"].items()) + "\n\n"
        body += agreement_evidence_body(item)
        body += "\n".join(footnote(src["id"],src["resource"]) for src in refs)
        record(f"frameworks/{route}.md", entry["title"], "GCA framework", note["description"], body, refs,
               [kind, listing["regulation"], *facet_tags(facets)], related,
               {**catalogue_metadata(item), "catalogue_start": listing["start"], "catalogue_end": listing["end"],
                "catalogue_rank": rank, "regime_label": listing["regulation"], "agreement_type": kind,
                **{x:note[x] for x in ("expected_buyer_go_live","buyer_launch_reported") if x in note}},
               primary, labelled_facets(facets))
        sample_rows.append((f"{code} {entry['title']}", route+".md"))

    other_rows = []
    for key, item in agreements.items():
        if key in framework_notes:
            continue
        facets = item["facets"]
        title = item["title"]
        search = item.get("search", {})
        pipeline = item.get("pipeline", {})
        supplement = item.get("supplement", {})
        data = catalogue_metadata(item)
        refs = catalogue_sources(item)
        type_evidence = "catalogue" if search and search.get("regulation_type") != "TBC" else "pipeline" if pipeline else "supplement"
        related = []
        if facets["instrument"] in vocabulary["terms"] and (search or pipeline or supplement):
            related.append(relation("usesTerm", "terms/" + facets["instrument"], type_evidence))
        if facets["regime"] in vocabulary["terms"]:
            regime_evidence = "catalogue" if search else "pipeline" if pipeline else "supplement"
            related.append(relation("usesTerm", "terms/" + facets["regime"], regime_evidence))
        kind = "GCA framework" if item["route"].startswith("frameworks/") else "GCA catalogue agreement"
        description = f"{facet_labels['instrument'][facets['instrument']]}. {facet_labels['lifecycle'][facets['lifecycle']]} in the source evidence."
        body = agreement_evidence_body(item) + "\n".join(footnote(src["id"], src["resource"]) for src in refs)
        source = next(iter(item["source_records"].values()))
        record(item["route"], title, kind, description, body, refs, facet_tags(facets), related, data,
               item["public_agreement_url"], labelled_facets(facets), source.get("observed_at"))
        label = f"{data['agreement_id']} {title}" if data.get("agreement_id") else title + " (reference to be confirmed)"
        if kind != "GCA framework":
            other_rows.append((label, item["route"].split("/", 1)[1]))

    framework_groups = {
        "live": ("Live framework listings", {"live", "partner-live"}),
        "historical": ("Expired and historical frameworks", {"expired", "reported-expired", "historical"}),
        "planned": ("Upcoming and proposed frameworks", {"future-pipeline", "planned-procurement", "procurement-underway",
                                                        "recently-awarded", "workbook-only", "partner-upcoming"}),
    }
    framework_index = [("Browse by catalogue facet", "facets/index.md"),
                       ("Other and unclassified catalogue agreements", "../agreements/index.md")]
    for group, (title, lifecycle) in framework_groups.items():
        folder = f"frameworks/{group}"
        entries = []
        for code, item in agreements.items():
            if item["route"].startswith("frameworks/") and item["facets"]["lifecycle"] in lifecycle:
                label = item["title"] if code.startswith("pipeline-") else f"{code} {item['title']}"
                entries.append((label, relpath(item["route"], folder)))
        framework_index.append((f"{title} ({len(entries)})", group + "/index.md"))
        index(folder + "/index.md", title, entries)
    index("frameworks/index.md", "GCA framework inventory", [*framework_index, *sample_rows])
    index("agreements/index.md", "Other and unclassified catalogue agreements", other_rows)
    dimensions = facet_profile["dimensions"]
    index("frameworks/facets/index.md", "Browse the GCA framework facets",
          ((label, key + "/index.md") for key, label in dimensions.items()))
    counts = facet_counts(agreements.values())
    for dimension, label in dimensions.items():
        folder = f"frameworks/facets/{dimension}"
        sections = [f"# {label}", "", "This index includes frameworks, other agreement types and records awaiting classification."]
        for key, count in sorted(counts[dimension].items(), key=lambda item: facet_labels[dimension][item[0]].casefold()):
            heading = f"## {facet_labels[dimension][key]} ({count})"
            if dimension == "category" and key in category_parents:
                heading += f" · {facet_labels['pillar'][category_parents[key]]}"
            matches = []
            for code, item in agreements.items():
                value = item["facets"][dimension]
                if key == value or (isinstance(value, list) and key in value):
                    title = item["title"] if code.startswith("pipeline-") else f"{code} {item['title']}"
                    matches.append(f"- {link(title, relpath(item['route'], folder))}")
            sections.extend(["", heading, "", *matches])
        files[folder + "/index.md"] = "\n".join(sections) + "\n"

    index("notices/index.md", "Source-linked procurement notices",
          [(n["label"] + " for " + code, n["id"]+".md") for code, item in framework_notes.items() for n in item.get("notices", [])])
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changed = []
    desired = materialise()
    relocated = []
    for previous, current in (("frameworks", "agreements"), ("agreements", "frameworks")):
        for path in (SOURCE / previous).glob("*.md"):
            name = f"{previous}/{path.name}"
            if name in desired or f"{current}/{path.name}" not in desired:
                continue
            header = path.read_text().split("\n---\n", 1)[0]
            if "by: GCA procurement OKF producer" not in header:
                raise ValueError(f"Preserve the authored file at the previous catalogue route: {name}")
            changed.append(name)
            relocated.append(path)
    for name, content in sorted(desired.items()):
        output = SOURCE / name
        if output.exists() and output.read_text() == content:
            continue
        changed.append(name)
        if not args.check:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(content)
    if not args.check:
        for path in relocated:
            path.unlink()
    if args.check and changed:
        raise SystemExit("Markdown differs from inventory-derived source: " + ", ".join(changed[:10]))
    print(f"Inventory-derived Markdown {'checked' if args.check else 'updated'} ({len(changed)} changed)")


if __name__ == "__main__":
    main()

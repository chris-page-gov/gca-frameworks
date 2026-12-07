#!/usr/bin/env python3
"""Build the local GCA Explorer and YAML-LD projections from OKF 0.3 Markdown."""

import argparse
from collections import Counter
from hashlib import sha256
from html import escape
from io import BytesIO
import json
from pathlib import Path
from posixpath import dirname, join, normpath
import re
import subprocess
import sys
from urllib.parse import quote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from jsonschema import Draft202012Validator, FormatChecker
from rdflib import Dataset, Literal, RDF, URIRef

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
ASSERTION_SCHEMA = ROOT / "profiles/semantic-assertion.schema.json"
OUTPUT = ROOT / "generated"
EXPLORER_REVISION = "fa0c887ab29d43770c3cc9e329bdf63644bab0eb"
NAMESPACE = "urn:okf:gca-procurement:"
PROFILE = NAMESPACE + "profile:v1"
VERSION = "0.2.0"
PROVENANCE = "http://www.w3.org/ns/prov#"
OKF_NS = "https://chris-page-gov.github.io/okf-explorer/ns#"
SNAPSHOT_DATE = "2026-12-03"
RELATIONS = {
    "usesTerm": ("uses term", "used by"),
    "feedsInto": ("feeds into", "receives input from"),
    "partOfStage": ("is part of", "includes"),
    "guidanceFor": ("provides guidance for", "has guidance"),
    "supportsRoute": ("supports route", "is supported by"),
    "hasPublishedNotice": ("has published notice", "identifies framework"),
    "evidencesStage": ("evidences stage", "is evidenced by"),
}
DATE_FIELDS = ("catalogue_start", "catalogue_end", "expected_buyer_go_live", "buyer_launch_reported")
CONTEXT = {
    "@version": 1.1,
    "gca": {"@id": NAMESPACE, "@prefix": True},
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dc": "http://purl.org/dc/terms/",
    "prov": PROVENANCE,
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "label": {"@id": "rdfs:label", "@language": "en-GB"},
    "definition": {"@id": "skos:definition", "@language": "en-GB"},
    "preferredLabel": {"@id": "skos:prefLabel", "@language": "en-GB"},
    "publisherSource": {"@id": "prov:wasDerivedFrom", "@type": "@id"},
    "source": {"@id": "dc:source", "@type": "@id"},
    "scheme": {"@id": "skos:inScheme", "@type": "@id"},
    "resource": {"@id": "rdfs:seeAlso", "@type": "@id"},
    "observationDate": {"@id": "gca:observationDate", "@type": "xsd:date"},
    "sourceObservationTime": {"@id": "gca:sourceObservationTime", "@type": "xsd:dateTime"},
    "title": {"@id": "dc:title", "@language": "en-GB"},
    "description": {"@id": "dc:description", "@language": "en-GB"},
    "sourceDigest": "gca:sourceDigest",
    "route": "gca:markdownPath",
    "nativeIdentifier": "dc:identifier",
    "regimeLabel": "gca:regimeLabel",
    "facetDimension": "gca:facetDimension",
    "facetCode": "gca:facetCode",
    "catalogueFacet": "gca:catalogueFacet",
    "ocid": "gca:procurementIdentifier",
    "noticeCode": "gca:noticeCode",
    "published": {"@id": "dc:issued", "@type": "xsd:date"},
    **{field: {"@id": "gca:" + field, "@type": "xsd:date"} for field in DATE_FIELDS},
    **{kind: {"@id": "gca:" + kind, "@type": "@id"} for kind in RELATIONS},
}


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()


def digest(value):
    return sha256(value).hexdigest()


def record_id(route):
    return NAMESPACE + "record:" + quote(route.removesuffix(".md"), safe="/-._")


def reference_iri(resource, origin, nodes):
    if not isinstance(resource, str) or any(char.isspace() for char in resource):
        raise ValueError(f"Invalid evidence URI on {origin}")
    parsed = urlsplit(resource)
    if parsed.scheme == "https" and parsed.hostname and not parsed.username and not parsed.password:
        return resource
    if parsed.scheme or parsed.netloc or parsed.query or parsed.fragment:
        raise ValueError(f"Unsupported evidence URI on {origin}")
    relative = resource.removeprefix("/") if resource.startswith("/") else join(dirname(origin), resource)
    target = normpath(relative)
    if target not in nodes:
        raise ValueError(f"Evidence on {origin} does not resolve to a bundle concept: {resource}")
    return record_id(target)


def catalogue_facets(nodes, dimensions, observed_at):
    records = []
    values = {key: {} for key in dimensions}
    for route, node in nodes.items():
        frontmatter = node["frontmatter"]
        source_facets = frontmatter.get("x-gca-facets")
        if source_facets is None:
            continue
        if source_facets.keys() != dimensions.keys():
            raise ValueError(f"Catalogue facet dimensions differ on {route}")
        memberships = {}
        for dimension, field in source_facets.items():
            terms = field if isinstance(field, list) else [field]
            codes = []
            for term in terms:
                key, label = term["id"], term["label"]
                if values[dimension].setdefault(key, label) != label:
                    raise ValueError(f"Conflicting {dimension} label for {key}")
                codes.append(key)
            if not codes or len(codes) != len(set(codes)):
                raise ValueError(f"Empty or repeated {dimension} facet on {route}")
            memberships[dimension] = codes
        data = frontmatter["x-gca-record"]
        source = frontmatter.get("resource") or frontmatter["sources"][0]["resource"]
        if not source.startswith("https://"):
            raise ValueError(f"Catalogue action needs a public source URL on {route}")
        records.append({"route": route, "title": node["title"], "reference": data.get("agreement_id"),
                        "framework": node["type"] == "GCA framework", "facets": memberships, "source": source})
    if not records:
        return None
    return {"schema": "gca-framework-facets.v1", "observed_at": observed_at,
            "dimensions": dimensions, "values": values, "records": records}


def make_graph(nodes, observed_at, shared_context, semantic_assertion, facets=None):
    scheme = NAMESPACE + "vocabulary"
    graph = [{"@id": scheme, "@type": "skos:ConceptScheme", "label": "GCA procurement vocabulary"}]
    rows = []
    assertions = []
    seen = set()
    types = {name: NAMESPACE + "class:" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
             for name in sorted({node["type"] for node in nodes.values()})}
    if len(set(types.values())) != len(types):
        raise ValueError("Concept types collide as IRIs")
    graph.extend({"@id": iri, "@type": "rdfs:Class", "label": name} for name, iri in types.items())
    graph.extend({"@id": NAMESPACE + kind, "@type": "rdf:Property", "label": labels[0]}
                 for kind, labels in RELATIONS.items())
    catalogue_terms = {}
    if facets:
        catalogue_terms = {record["route"]: record["facets"] for record in facets["records"]}
        for dimension, values in facets["values"].items():
            for code, label in values.items():
                graph.append({"@id": NAMESPACE + f"facet:{dimension}:{code}", "@type": "skos:Concept",
                              "preferredLabel": label, "facetDimension": dimension, "facetCode": code, "scheme": scheme})

    for route, node in nodes.items():
        frontmatter = node["frontmatter"]
        data = frontmatter.get("x-gca-record", {})
        source_entries = frontmatter.get("sources", [])
        sources = {entry["id"]: entry for entry in source_entries}
        if len(sources) != len(source_entries) or not sources:
            raise ValueError(f"Missing or duplicate source identifiers on {route}")
        source_iris = [reference_iri(entry["resource"], route, nodes) for entry in sources.values()]
        subject = record_id(route)
        semantic = {"@id": subject, "@type": [types[node["type"]]], "label": node["title"],
                    "description": node["description"], "route": route, "source": sorted(set(source_iris))}
        if node["type"] == "Controlled term":
            semantic["@type"].append("skos:Concept")
            semantic.update(preferredLabel=node["title"], definition=node["description"], scheme=scheme)
        if frontmatter.get("resource"):
            semantic["resource"] = reference_iri(frontmatter["resource"], route, nodes)
        if node["type"] in {"GCA framework", "GCA catalogue agreement"}:
            semantic.update({target: data[key] for key, target in (("agreement_id", "nativeIdentifier"),
                              ("regime_label", "regimeLabel")) if key in data})
            semantic.update({field: data[field] for field in DATE_FIELDS if field in data})
        if route in catalogue_terms:
            semantic["catalogueFacet"] = [f"{dimension}:{code}" for dimension, codes in catalogue_terms[route].items()
                                          for code in codes]
        if node["type"] == "Procurement notice":
            semantic.update(nativeIdentifier=data["identifier"], ocid=data["ocid"],
                            noticeCode=data["type"], published=data["published"])
        graph.append(semantic)

        for index, rel in enumerate(frontmatter.get("x-gca-relationships", [])):
            kind, target, source_id = (rel[k] for k in ("predicate", "target", "evidence"))
            signature = (route, kind, target)
            if kind not in RELATIONS or target not in nodes or source_id not in sources or signature in seen:
                raise ValueError(f"Invalid or duplicate semantic assertion on {route}: {rel}")
            seen.add(signature)
            entry = sources[source_id]
            iri = reference_iri(entry["resource"], route, nodes)
            target_iri = record_id(target)
            predicate = NAMESPACE + kind
            assertion = NAMESPACE + "assertion:" + digest(json_bytes(signature))
            label, inverse = RELATIONS[kind]
            publisher = entry.get("author", "GCA procurement OKF producer")
            rights = "Source citation and metadata. Refer to publisher terms for underlying content."
            if not iri.startswith("https://"):
                raise ValueError(f"Semantic relationship evidence must point to a publisher URL: {route}")
            rights_source = entry.get("x-gca-rights", iri)
            observed = entry.get("x-gca-observed-at", observed_at)
            source_value = {"relationship": rel, "source_entry": entry}
            proof = {
                "@id": assertion + ":evidence",
                "type": "SourceLocator",
                "url": iri,
                "label": publisher,
                "source_artifact": route,
                "source_field": f"x-gca-relationships[{index}]",
                "source_value_sha256": digest(json_bytes(source_value)),
                "source_value_hash_canonicalization": "UTF-8 sorted-key JSON with trailing line feed",
                "retrieved_at": observed,
            }
            if entry.get("x-gca-response-sha256"):
                proof["source_sha256"] = entry["x-gca-response-sha256"]
            row = {
                "id": assertion, "source": route, "target": target, "kind": label, "label": label,
                "inverse_label": inverse, "source_iri": subject, "target_iri": target_iri,
                "source_route": route.removesuffix(".md"), "target_route": target.removesuffix(".md"),
                "predicate": predicate, "assertion_status": "normalized", "assertion_scope": "real-world",
                "authority": {"class": "derived", "label": publisher, "source": iri},
                "derivation": NAMESPACE + "method:normalise-publisher-evidence",
                "observed_at": observed, "evidence": [proof],
                "rights": {"source": rights_source, "assertion": rights},
            }
            serialised = semantic_assertion(row)
            serialised["observationDate"] = SNAPSHOT_DATE
            serialised["publisherSource"] = iri
            semantic.setdefault(kind, []).append(target_iri)
            rows.append(row)
            assertions.append(serialised)

    context = {**shared_context, **CONTEXT,
               "RelationshipAssertion": {"@id": OKF_NS + "RelationshipAssertion",
                                         "@context": shared_context["assertions"]["@context"]}}
    return {"@context": context, "@id": PROFILE, "@graph": graph + assertions}, rows, assertions



def assert_graph_parity(normalised, rows, nodes, facets):
    dataset = Dataset().parse(data=normalised.decode(), format="nquads")
    rdf_assertions = {s for s, _, _, _ in dataset.quads((None, RDF.type, RDF.Statement, None))}
    if len(rdf_assertions) != len(rows):
        raise ValueError("RDF statement count differs from the assertion index")
    graph_edges = set()
    for row in rows:
        assertion = URIRef(row["id"])
        triple = tuple(URIRef(row[key]) for key in ("source_iri", "predicate", "target_iri"))
        if [(assertion, field, value) for field, value in zip((RDF.subject, RDF.predicate, RDF.object), triple)
                if not any(dataset.quads((assertion, field, value, None)))]:
            raise ValueError(f"Reification differs from the assertion index: {row['id']}")
        evidence = URIRef(row["evidence"][0]["url"])
        if not any(dataset.quads((assertion, URIRef(PROVENANCE + "wasDerivedFrom"), evidence, None))):
            raise ValueError(f"RDF assertion lacks its designated source: {row['id']}")
        graph_edges.add(triple)
    direct_edges = {(s,p,o) for kind in RELATIONS
                    for s,p,o,_ in dataset.quads((None, URIRef(NAMESPACE + kind), None, None))}
    if direct_edges != graph_edges:
        raise ValueError("Direct RDF relations and the reified assertion index differ")
    for route in nodes:
        if not any(dataset.quads((URIRef(record_id(route)), URIRef(CONTEXT["rdfs"] + "label"), None, None))):
            raise ValueError(f"No human-readable label in the semantic graph for {route}")
    if facets:
        expected_memberships = {
            (URIRef(record_id(record["route"])), Literal(f"{dimension}:{code}"))
            for record in facets["records"]
            for dimension, codes in record["facets"].items()
            for code in codes
        }
        actual_memberships = {(subject, value) for subject, _, value, _ in dataset.quads(
            (None, URIRef(NAMESPACE + "catalogueFacet"), None, None))}
        if actual_memberships != expected_memberships:
            raise ValueError("RDF catalogue facet memberships differ from the Reader")


def package(files):
    archive = BytesIO()
    with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=9) as zip_file:
        for path, contents in sorted(files.items()):
            entry = ZipInfo(path, (2026, 12, 3, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            zip_file.writestr(entry, contents)
    return archive.getvalue()


def walkthrough_files(nodes):
    route = "walkthrough.md"
    if route not in nodes:
        return {}
    example = nodes[route]
    marketplace = nodes["frameworks/rm6369.md"]
    data = marketplace["frontmatter"]["x-gca-record"]
    dates = (data["catalogue_start"], data["expected_buyer_go_live"])
    if any(value not in marketplace["body"] for value in ("1 October 2026", "18 January 2027")):
        raise ValueError("The worked example no longer agrees with the visible Marketplace evidence")
    if dates != ("2026-10-01", "2027-01-18"):
        raise ValueError("Update the worked example and its checks before changing these observed dates")
    primary = escape(marketplace["frontmatter"]["resource"], quote=True)
    rule = escape(example["frontmatter"]["sources"][-1]["resource"], quote=True)
    page = """<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Can a council use The Marketplace now?</title>
<style>
  html { color-scheme: light; background: #eef3f5; color: #122830; font: 1.075rem/1.55 system-ui, sans-serif; }
  body { margin: 0; }
  main { max-width: 52rem; margin: 4rem auto; padding: 0 1.25rem 3rem; }
  h1 { font-size: clamp(2rem, 6vw, 3.5rem); line-height: 1.07; margin: .4rem 0 1.3rem; max-width: 19ch; }
  h2 { line-height: 1.2; margin-top: 2rem; }
  section, .date { padding: 1.25rem; background: white; border-radius: .45rem; }
  .dates { display: grid; grid-template-columns: repeat(auto-fit, minmax(15rem, 1fr)); gap: .7rem; padding: 0; }
  .date { list-style: none; border-top: .35rem solid #007077; }
  .date:last-child { border-top-color: #ad561a; }
  .date time { display: block; font-size: 1.7rem; font-weight: 700; }
  a { color: #075b66; text-underline-offset: .15em; }
  a:focus-visible { outline: .22rem solid #a65400; outline-offset: .2rem; }
</style>
<main>
  <div>GCA procurement · worked example</div>
  <h1>Can a council use The Marketplace now?</h1>
  <p>GCA publishes two dates for agreement RM6369. The question is whether a council could buy through it on 3 December 2026.</p>
  <ul class="dates">
    <li class="date"><time datetime="2026-10-01">1 October 2026</time>Catalogue start</li>
    <li class="date"><time datetime="2027-01-18">18 January 2027</time>Expected buyer go-live</li>
  </ul>
  <p>Check the overview and the Description on the <a href="AGREEMENT_URL">GCA agreement page</a>.</p>
  <h2>What a buyer can establish</h2>
  <section aria-label="Worked answer">
    <p>The catalogue date alone cannot establish buyer access that week. The later date is provisional. Confirm access for the intended purchase date with GCA.</p>
    <p>To establish whether an award without competition is available, check buyer and lot eligibility, the current agreement terms and the applicable <a href="RULE_URL">Cabinet Office framework guidance</a>.</p>
  </section>
  <p><a href="walkthrough.md">Read the source-linked walkthrough</a> · <a href="ai-context.md">Open the machine-readable evidence packet</a></p>
  <p id="marketplace-tools">Open the evidence packet to inspect the worked question and its sources.</p>
</main>
<script type="module" src="walkthrough-webmcp.js"></script>"""
    page = page.replace("AGREEMENT_URL", primary).replace("RULE_URL", rule) + "\n"
    selected = [route, "frameworks/rm6369.md", "frameworks/rm6391.md", "process/buy-under-framework.md"]
    packet = [
        "# Evidence packet for the GCA Marketplace question",
        "Question for a reading assistant. On 3 December 2026, could a council rely on the catalogue start to use The Marketplace that week? What evidence would support award without competition?",
        "Use the dated evidence below. Cite record routes and publisher URLs for each claim. Keep uncertain dates and missing buyer or lot evidence visible.",
    ]
    for key in selected:
        node = nodes[key]
        packet.append(f"## Record: {key}\n\n{node['body']}")
        packet.append("Source references\n\n" + "\n".join(
            f"- {entry['id']} — {entry['resource']}" for entry in node["frontmatter"]["sources"]))
    evidence_packet = ("\n\n".join(packet) + "\n").encode()
    page_tools = (ROOT / "scripts/walkthrough_webmcp.js").read_text()
    page_tools = page_tools.replace("__PACKET_SHA256__", digest(evidence_packet)).replace(
        "__CONTEXT_ROUTES__", json.dumps(selected))
    return {"walkthrough.html": page.encode(), "ai-context.md": evidence_packet,
            "walkthrough-webmcp.js": page_tools.encode()}


def desired_files(source, inspector, semantic_tool, semantic_assertion, shared_context):
    receipt, core = inspector(source)
    if not receipt["core_conformant"] or not receipt["declares_okf_0_3"] or core is None:
        raise ValueError("Independent OKF core check failed: " + str(receipt["errors"]))
    nodes = core["nodes"]
    snapshot_data = core["meta"]["frontmatter"]
    observed_at = snapshot_data.get("x-gca-snapshot-observed-at", SNAPSHOT_DATE + "T00:00:00Z")
    facets = catalogue_facets(nodes, snapshot_data.get("x-gca-facet-dimensions", {}), observed_at)
    doc, rows, assertions = make_graph(nodes, observed_at, shared_context, semantic_assertion, facets)
    validator = Draft202012Validator(json.loads(ASSERTION_SCHEMA.read_text()), format_checker=FormatChecker())
    for assertion in assertions:
        error = next(validator.iter_errors(assertion), None)
        if error:
            raise ValueError(f"Shared assertion schema rejected {assertion['@id']}: {error.message}")
    yaml_ld = semantic_tool.render_yaml_ld(doc)
    round_trip = semantic_tool.materialize_yaml_ld(yaml_ld)
    if round_trip.document != doc:
        raise ValueError("YAML-LD round-trip lost source data")
    normalised = semantic_tool.normalize_json_ld(json.loads(round_trip.json_ld))
    if round_trip.normalized_graph_sha256 != digest(normalised):
        raise ValueError("YAML-LD and JSON-LD RDF digests differ")
    assert_graph_parity(normalised, rows, nodes, facets)

    markdown = {path.relative_to(source).as_posix(): path.read_bytes() for path in source.rglob("*.md")}
    snapshot = digest(json_bytes({path:digest(data) for path,data in sorted(markdown.items())}))
    semantic_pairs = {(row["source"], row["target"]) for row in rows}
    reader = {**core, "bundle_id": "gca-procurement", "version": VERSION, "snapshot": snapshot,
              "edges": rows + [r for r in core["edges"] if (r["source"], r["target"]) not in semantic_pairs]}
    reader_json = (json.dumps(reader, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n").encode()
    if len(reader_json) > 16 * 1024 * 1024:
        raise ValueError("Reader descriptor exceeds Explorer's 16 MiB import limit")
    files = {"okf-bundle.json": reader_json, "okf-bundle.yamlld": yaml_ld.encode(),
             "okf-bundle.jsonld": round_trip.json_ld.encode(), "okf-bundle.nq": normalised,
             "core-source-check.json": json_bytes(receipt),
             "okf-relationships.json": json_bytes(rows)}
    if facets:
        files["framework-facets.json"] = json_bytes(facets)
        template = (ROOT / "scripts/framework_catalogue_page.html").read_text()
        payload = json.dumps(facets, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
        files["framework-catalogue.html"] = template.replace("__CATALOGUE_DATA__", payload).encode()
    files.update(walkthrough_files(nodes))
    files["LICENSE_DECISIONS.md"] = (ROOT / "LICENSE_DECISIONS.md").read_bytes()
    if "walkthrough.md" in markdown:
        files["walkthrough.md"] = markdown["walkthrough.md"]
    manifest = {"schema": "gca-procurement-okfplus-manifest.v1", "okf_version": "0.3",
                "producer": {"name": "gca-frameworks", "version": reader["version"]},
                "profile": PROFILE, "snapshot": snapshot, "observation_date": SNAPSHOT_DATE,
                "explorer_revision": EXPLORER_REVISION, "concepts": len(nodes), "markdown_files": len(markdown),
                "concept_types": dict(Counter(node["type"] for node in nodes.values())),
                "core_reference_pairs": len(core["edges"]), "semantic_assertions": len(rows),
                "rdf_statements": round_trip.normalized_statements, "rdf_sha256": digest(normalised),
                "files": {name: {"sha256": digest(data), "bytes":len(data)} for name,data in files.items()},
                "artifacts": [{"path": name, "sha256": digest(data), "bytes": len(data)}
                              for name, data in sorted(files.items())]}
    files["manifest.json"] = json_bytes(manifest)
    files["gca-procurement-okfplus.zip"] = package({**markdown, **files})
    return files, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--explorer", type=Path, required=True, help="Pinned OKF Explorer checkout")
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    explorer = args.explorer.resolve()
    revision = subprocess.check_output(["git", "-C", str(explorer), "rev-parse", "HEAD"], text=True).strip()
    if revision != EXPLORER_REVISION:
        parser.error(f"Explorer must be at {EXPLORER_REVISION}")
    consumer_lock = json.loads((ROOT / "research/consumer-lock.json").read_text())
    for name, record in consumer_lock["tools"].items():
        if digest((explorer / name).read_bytes()) != record["sha256"]:
            parser.error(f"Pinned Explorer tool differs: {name}")
    sys.path.insert(0, str(explorer / "scripts"))
    from check_okf_03_source import inspect_bundle
    from build_okf_bundle import semantic_assertion
    import okf_semantic

    shared_context = json.loads((explorer / "profiles/bundle-wiki/v1/semantic-context.jsonld").read_text())["@context"]
    files, manifest = desired_files(args.source, inspect_bundle, okf_semantic, semantic_assertion, shared_context)
    if args.check:
        different = [name for name,data in files.items()
                     if not (args.output / name).is_file() or (args.output / name).read_bytes() != data]
        if different:
            raise SystemExit("Generated bundle differs: " + ", ".join(different))
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        for name, data in files.items():
            path = args.output / name
            temporary = path.with_suffix(path.suffix + ".tmp")
            temporary.write_bytes(data)
            temporary.replace(path)
    print(json.dumps({k:v for k,v in manifest.items() if k != "files"}, indent=2))


if __name__ == "__main__":
    main()

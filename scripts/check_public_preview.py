#!/usr/bin/env python3
"""Verify a built procurement preview and optionally stage its immutable Pages tree."""

import argparse
from hashlib import sha256
from html import escape
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
from posixpath import normpath
import re
import shutil
import subprocess
from tarfile import open as open_tar
from urllib.parse import unquote, urlencode, urlsplit
from zipfile import ZipFile

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/chris-page-gov/gca-frameworks"
PAGES = "https://chris-page-gov.github.io/gca-frameworks/"
EXPLORER = "https://chris-page-gov.github.io/okf-explorer/explore/"
REQUIRED = {"okf-bundle.json", "okf-bundle.yamlld", "okf-bundle.jsonld", "okf-bundle.nq",
            "core-source-check.json", "walkthrough.html", "walkthrough.md", "ai-context.md", "walkthrough-webmcp.js",
            "okf-relationships.json", "LICENSE_DECISIONS.md"}
ARCHIVE = "gca-procurement-okfplus.zip"
PERSONA_SOURCE = PurePosixPath("docs/personas")
PERSONA_OUTPUT = "personas"
EVALUATION_SOURCE = f"{PERSONA_SOURCE}/evaluation-results.json"
PERSONA_STYLE = """html { background: #eef3f5; color: #122830; font: 1.05rem/1.55 system-ui, sans-serif; }
main { box-sizing: border-box; max-width: 76rem; margin: 2.5rem auto; padding: 0 1.2rem 3rem; }
h1, h2 { line-height: 1.2; }
h2 { margin-top: 2rem; }
a { color: #075b66; text-underline-offset: .15em; }
a:focus-visible { outline: .2rem solid #a65400; outline-offset: .2em; }
.table-scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
th, td { text-align: left; padding: .55rem .7rem; border: 1px solid #aebfc4; vertical-align: top; }
th { background: #dce8ec; }
td:nth-child(3) { min-width: 9em; }
"""


def digest(data):
    return sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_catalogue(directory, reader):
    facets = json.loads((directory / "framework-facets.json").read_bytes())
    require(facets["schema"] == "gca-framework-facets.v1", "Unexpected framework facet schema")
    rows = {row["route"]: row for row in facets["records"]}
    expected = {route for route, node in reader["nodes"].items() if "x-gca-facets" in node["frontmatter"]}
    require(rows.keys() == expected and len(rows) == len(facets["records"]), "Catalogue routes differ from the Reader")
    references = [row["reference"].casefold() for row in rows.values() if row["reference"]]
    require(len(references) == len(set(references)), "Catalogue contains a duplicate published agreement reference")
    for route, row in rows.items():
        node = reader["nodes"][route]
        require(row["framework"] == (node["type"] == "GCA framework"), f"Wrong scope: {route}")
        require(row["reference"] == node["frontmatter"]["x-gca-record"].get("agreement_id"), f"Wrong reference: {route}")
        require(row["reference"] != "TBC", f"Placeholder used as an agreement identity: {route}")
        for dimension, field in node["frontmatter"]["x-gca-facets"].items():
            terms = field if isinstance(field, list) else [field]
            require(row["facets"][dimension] == [term["id"] for term in terms], f"Facet membership differs: {route}")
            for term in terms:
                require(facets["values"][dimension][term["id"]] == term["label"], f"Facet label differs: {route}")
    page = (directory / "framework-catalogue.html").read_text()
    payload = re.search(r'<script id="catalogue-data" type="application/json">(.*?)</script>', page, re.DOTALL)
    require(payload is not None and json.loads(payload[1]) == facets, "Browser and machine-readable facets differ")


def inspect(directory, source_commit):
    manifest_data = (directory / "manifest.json").read_bytes()
    manifest = json.loads(manifest_data)
    shapes = manifest["files"]
    require(REQUIRED <= shapes.keys(), "The bundle is missing a required publication asset")
    require(shapes == {row["path"]: {"sha256": row["sha256"], "bytes": row["bytes"]}
                       for row in manifest["artifacts"]}, "Manifest inventories differ")
    for name, proof in shapes.items():
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]+", name), f"Unsafe asset path {name}")
        data = (directory / name).read_bytes()
        require(len(data) == proof["bytes"] and digest(data) == proof["sha256"], f"Asset differs: {name}")
    reader = json.loads((directory / "okf-bundle.json").read_bytes())
    require(reader["okf_version"] == manifest["okf_version"] == "0.3", "Expected OKF 0.3")
    require(reader["snapshot"] == manifest["snapshot"], "Reader and graph snapshot differ")
    require(digest((directory / "okf-bundle.nq").read_bytes()) == manifest["rdf_sha256"],
            "Canonical graph digest differs")
    case = reader["nodes"]["frameworks/rm6369.md"]["frontmatter"]["x-gca-record"]
    require(case.get("catalogue_start") == "2026-10-01" and case.get("expected_buyer_go_live") == "2027-01-18",
            "Reader does not retain the two distinct Marketplace dates")
    require("eligibility" not in case and "call_off_awards" not in case,
            "The worked example cannot provide individual eligibility or award evidence")
    require(any(edge["source"] == "frameworks/rm6369.md" and edge["target"] == "process/buy-under-framework.md"
                and edge.get("predicate", "").endswith(":supportsRoute") for edge in reader["edges"]),
            "The evidenced framework-to-procedure route is missing")
    if any("x-gca-facets" in node["frontmatter"] for node in reader["nodes"].values()):
        require({"framework-facets.json", "framework-catalogue.html"} <= shapes.keys(), "Catalogue assets are missing")
        verify_catalogue(directory, reader)
    with ZipFile(directory / ARCHIVE) as archive:
        require(archive.testzip() is None, "The portable package is damaged")
        require(archive.read("manifest.json") == manifest_data, "The portable manifest differs")
        for name, proof in shapes.items():
            require(digest(archive.read(name)) == proof["sha256"], f"Portable asset differs: {name}")
        wanted = ("index.md", "frameworks/rm6369.md", "frameworks/rm6391.md",
                  "process/buy-under-framework.md", "walkthrough.md")
        for path in wanted:
            authored = subprocess.check_output(["git", "show", f"{source_commit}:source/{path}"], cwd=ROOT)
            require(archive.read(path) == authored, f"Portable source differs from the pinned commit: {path}")

    return {
        "schema": "gca-procurement-public-preview.v1",
        "source_commit": source_commit,
        "snapshot": manifest["snapshot"],
        "explorer_revision": manifest["explorer_revision"],
        "manifest_sha256": digest(manifest_data),
        "archive_sha256": digest((directory / ARCHIVE).read_bytes()),
        "reader_sha256": shapes["okf-bundle.json"]["sha256"],
        "markdown_concepts": manifest["concepts"],
    }, {*shapes, "manifest.json", ARCHIVE}



def checked_markdown(directory, source_commit, receipt):
    proof = json.loads((directory / "core-source-check.json").read_bytes())["inspection"]["markdown_sha256"]
    committed = subprocess.check_output(["git", "archive", source_commit, "source"], cwd=ROOT)
    with open_tar(fileobj=BytesIO(committed)) as tree:
        tracked = {member.name.removeprefix("source/"): digest(tree.extractfile(member).read())
                   for member in tree if member.isfile() and member.name.endswith(".md")}
    require(tracked == proof, "Published Markdown differs from the checksummed source commit")
    with ZipFile(directory / ARCHIVE) as archive:
        sources = {name: archive.read(name) for name in sorted(tracked)}
    for name, data in sources.items():
        require(digest(data) == proof[name], f"Published Markdown differs from the source check: {name}")
    receipt["source_pages"] = {"count": len(sources), "proof": "core-source-check.json"}
    return sources


def evaluation_receipt(tracked, source_commit):
    if EVALUATION_SOURCE not in tracked:
        return {}
    raw = subprocess.check_output(["git", "show", f"{source_commit}:{EVALUATION_SOURCE}"], cwd=ROOT)
    report = json.loads(raw)
    require(report["schema"] == "gca-live-persona-evaluation.v1", "Unexpected persona evaluation schema")
    for key in ("reader_sha256", "snapshot"):
        require(re.fullmatch(r"[0-9a-f]{64}", report["retest_release"][key]),
                f"Invalid persona evaluation {key}")
    story_ids = {entry["id"] for entry in report["stories"]}
    step_ids = {entry["id"] for entry in report["interactions"]}
    require(len(story_ids) == len(report["stories"]) == 75, "Persona evaluation must include all 75 stories")
    require(len(step_ids) == len(report["interactions"]) == 375 and
            step_ids == {f"{story}.{step}" for story in story_ids for step in range(1, 6)},
            "Persona evaluation must include each story's five distinct interaction outcomes")
    require(all(item["outcome"] in {"works", "partial", "blocked"} for item in report["interactions"]),
            "Persona evaluation contains an untested interaction")
    require(f"{PERSONA_SOURCE}/evaluation.md" in tracked, "The readable evaluation is missing")
    return {f"{PERSONA_OUTPUT}/evaluation-results.json": raw}


def render_personas(source_commit):
    tracked = set(subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", source_commit], cwd=ROOT, text=True
    ).splitlines())
    sources = sorted(path for path in tracked if PurePosixPath(path).parent == PERSONA_SOURCE and path.endswith(".md"))
    require(f"{PERSONA_SOURCE}/index.md" in sources, "The public persona index is missing")
    parser = MarkdownIt("commonmark", {"html": False}).enable("table")
    pages = evaluation_receipt(tracked, source_commit)
    for source in sources:
        markdown = subprocess.check_output(["git", "show", f"{source_commit}:{source}"], cwd=ROOT, encoding="utf-8")
        require(markdown.startswith("# "), f"A first-level heading is required in {source}")
        title = markdown.splitlines()[0][2:]
        tokens = parser.parse(markdown.replace("<br>", " · "))
        for index, token in enumerate(tokens):
            if token.type == "heading_open":
                heading = tokens[index + 1].content.lower()
                token.attrSet("id", re.sub(r"[^\w -]", "", heading).replace(" ", "-"))
            for child in token.children or ():
                if child.type != "link_open":
                    continue
                href = urlsplit(child.attrGet("href"))
                if not href.path or href.scheme or href.netloc:
                    continue
                relative = normpath(f"{PERSONA_SOURCE}/{unquote(href.path)}")
                require(relative in tracked, f"Unresolved link in {source}: {href.path}")
                fragment = f"#{href.fragment}" if href.fragment else ""
                if relative in sources:
                    target = PurePosixPath(relative).with_suffix(".html").name
                elif relative == EVALUATION_SOURCE:
                    target = PurePosixPath(relative).name
                else:
                    target = f"{REPOSITORY}/blob/{source_commit}/{relative}"
                child.attrSet("href", target + fragment)
        body = parser.renderer.render(tokens, parser.options, {})
        body = body.replace('<table>', '<div class="table-scroll"><table>').replace(
            "</table>", "</table></div>"
        )
        filename = PurePosixPath(source).with_suffix(".html").name
        pages[f"{PERSONA_OUTPUT}/{filename}"] = f"""<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · GCA procurement OKF+</title>
<style>{PERSONA_STYLE}</style>
<main>
<nav aria-label="Breadcrumb"><a href="../">GCA procurement OKF+</a> / <a href="index.html">Personas</a></nav>
{body}</main>
</html>
""".encode("utf-8")
    return pages


def stage(directory, destination, seal, files, pages, sources):
    destination.mkdir(parents=True, exist_ok=False)
    for name in sorted(files):
        shutil.copyfile(directory / name, destination / name)
    for name, data in (sources | pages).items():
        target = destination / name
        if target.is_file():
            require(target.read_bytes() == data, f"Published Markdown collides with a release artefact: {name}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (destination / ".nojekyll").touch()
    (destination / "preview.json").write_text(json.dumps(seal, indent=2) + "\n")
    reader_url = EXPLORER + "?" + urlencode({"bundle": PAGES + "okf-bundle.json"}) + "#walkthrough.md"
    source_url = REPOSITORY + "/tree/" + seal["source_commit"] + "/source"
    catalogue_link = ""
    if "framework-catalogue.html" in files:
        catalogue_link = '<li><a href="framework-catalogue.html">Browse and filter the framework catalogue</a></li>'
    scope = "the framework catalogue" if catalogue_link else "five recent framework records"
    evaluation_link = ('<li><a href="personas/evaluation.html">Read the live persona evaluation</a></li>'
                       if f"{PERSONA_OUTPUT}/evaluation.html" in pages else "")
    (destination / "index.html").write_text(f"""<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>GCA procurement OKF+</title>
<style>
html {{ background: #eef3f5; color: #122830; font: 1.1rem/1.55 system-ui, sans-serif; }}
main {{ box-sizing: border-box; max-width: 48rem; margin: 3.5rem auto; padding: 0 1.2rem 3rem; }}
h1 {{ line-height: 1.1; font-size: clamp(2.3rem, 7vw, 3.5rem); margin: .45rem 0 1rem; }}
a {{ color: #075b66; text-underline-offset: .15em; }}
a:focus-visible {{ outline: .2rem solid #a65400; outline-offset: .2rem; }}
</style>
<main>
  <h1>GCA procurement OKF+</h1>
  <p>Independent research preview. Follow the procurement lifecycle, explore {scope} and inspect the official sources.</p>
  <ul>
    <li><a href="{escape(reader_url, quote=True)}">Open in OKF Explorer</a></li>
    {catalogue_link}
    <li><a href="walkthrough.html">Read the Marketplace worked example</a></li>
    <li><a href="personas/index.html">Explore procurement personas and OKF user stories</a></li>
    {evaluation_link}
    <li><a href="{ARCHIVE}">Download the source, evidence and graph</a></li>
    <li><a href="okf-bundle.yamlld">Read the YAML-LD graph</a></li>
    <li><a href="ai-context.md">Read the portable evidence packet</a></li>
    <li><a href="{source_url}">Browse the pinned source on GitHub</a></li>
    <li><a href="preview.json">Check this publication's identity</a></li>
    <li><a href="LICENSE_DECISIONS.md">Read source attribution and rights</a></li>
  </ul>
  <p>Snapshot observed on 3 December 2026. Check current documents and agreement terms for a procurement decision.</p>
</main>
""", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=ROOT / "generated")
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--stage", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit must be a full commit SHA")
    seal, files = inspect(args.directory, args.source_commit)
    sources = checked_markdown(args.directory, args.source_commit, seal)
    pages = render_personas(args.source_commit)
    seal["persona_pages"] = {name: {"bytes": len(data), "sha256": digest(data)} for name, data in pages.items()}
    if args.stage:
        stage(args.directory, args.stage, seal, files, pages, sources)
    print(json.dumps(seal, indent=2))


if __name__ == "__main__":
    main()

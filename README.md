# GCA procurement OKF+

An independent Open Knowledge Format 0.3 bundle with a YAML-LD graph for the UK public procurement lifecycle and the Government Commercial Agency (GCA) framework inventory. It uses GCA terminology, Cabinet Office technical guidance, the Government Commercial Function's Procurement Pathway and source-linked Find a Tender evidence. Snapshot observed 3 December 2026.

- [Start with the procurement index](source/index.md).
- [Browse the framework inventory](source/frameworks/index.md) and its [facet indexes](source/frameworks/facets/index.md).
- [Work through the Marketplace example](source/walkthrough.md).
- [Explore the procurement personas and OKF user stories](docs/personas/index.md) and [read the live evaluation](docs/personas/evaluation.md).
- [Read the ontology research](research/ontology.md), [the controlled vocabulary](research/vocabulary.yaml) and [coverage by source](research/coverage.md).
- [Read the semantic profile](research/semantic-profile.md), [local validation](docs/validation.md) and [producer handover](docs/resume-work.md).

A local build writes the generated package under `generated/`. Open `generated/framework-catalogue.html` to search and combine facets. Use `generated/framework-facets.json` for the same memberships in scripts. Load `generated/okf-bundle.json` with the **File** control in [OKF Explorer](https://chris-page-gov.github.io/okf-explorer/explore/). The portable ZIP includes the Markdown source, catalogue and semantic projections.

The coverage report records the bounds of the public framework inventory, the historic sources and the five agreements with reviewed document indexes. Check current guidance and the applicable agreement when making a procurement decision. The [public Pages site](https://chris-page-gov.github.io/gca-frameworks/) serves the published bundle, catalogue, walkthrough and personas. The [publication identity](https://chris-page-gov.github.io/gca-frameworks/preview.json) identifies the exact revision on Pages.

## Rebuild locally

Use the reviewed Explorer checkout at `fa0c887ab29d43770c3cc9e329bdf63644bab0eb` with its locked CPython 3.12.11 and uv 0.13.4 environment. From that checkout, set `gca_producer` to the absolute path of this repository and run:

```sh
uv run --locked python "$gca_producer/scripts/materialise_source.py" --check
uv run --locked python "$gca_producer/scripts/build_bundle.py" --explorer "$PWD"
uv run --locked python "$gca_producer/scripts/build_bundle.py" --explorer "$PWD" --check
```

Update inventory-derived metadata in `research/` and run the materialiser to refresh the corresponding Markdown. The bundle builder reads the Markdown and writes the projections. The [central standards and bundle catalogue register](https://github.com/chris-page-gov/okf-explorer/blob/main/docs/okf-standards.md) and its [machine register](https://raw.githubusercontent.com/chris-page-gov/okf-explorer/main/registry/okf-standards.json) identify the core and historical profiles.

The optional research capture commands `scripts/capture_framework_catalogue.py` and `scripts/capture_agreement_changes.py` each take an output JSON path. They read public sources. Run them into new dated files when collecting fresh evidence and review the results before changing the offline build inputs.

# GCA procurement OKF+

An independent Open Knowledge Format 0.3 bundle with a YAML-LD graph for the UK public procurement lifecycle and five recent Government Commercial Agency frameworks. It uses GCA terminology, Cabinet Office technical guidance, the Government Commercial Function's Procurement Pathway and source-linked Find a Tender evidence. Snapshot observed 3 December 2026.

- [Start with the procurement index](source/index.md).
- [Explore the recent framework sample](source/frameworks/index.md).
- [Work through the Marketplace example](source/walkthrough.md).
- [Read the ontology research](research/ontology.md), [the controlled vocabulary](research/vocabulary.yaml) and [coverage by source](research/coverage.md).
- [Read the semantic profile](research/semantic-profile.md), [local validation](docs/validation.md) and [producer handover](docs/resume-work.md).

A local build writes the generated package under `generated/`. Load `generated/okf-bundle.json` with the **File** control in [OKF Explorer](https://chris-page-gov.github.io/okf-explorer/explore/). Its Markdown source and YAML-LD, JSON-LD and N-Quads are in `generated/gca-procurement-okfplus.zip`.

The generated preview has a separate publication and verification record from the source. The sample covers the complete lifecycle conceptually. Its framework, notice and document evidence has explicit boundaries in the coverage report. Check current guidance and the applicable agreement when making a procurement decision.

## Rebuild locally

Use the reviewed Explorer checkout at `fa0c887ab29d43770c3cc9e329bdf63644bab0eb` with its locked CPython 3.12.11 and uv 0.13.4 environment. From that checkout, set `gca_producer` to the absolute path of this repository and run:

```sh
uv run --locked python "$gca_producer/scripts/materialise_source.py" --check
uv run --locked python "$gca_producer/scripts/build_bundle.py" --explorer "$PWD"
uv run --locked python "$gca_producer/scripts/build_bundle.py" --explorer "$PWD" --check
```

Update inventory-derived metadata in `research/` and run the materialiser to refresh the corresponding Markdown. The bundle builder reads the Markdown and writes the projections. The [central standards and bundle catalogue register](https://github.com/chris-page-gov/okf-explorer/blob/main/docs/okf-standards.md) and its [machine register](https://raw.githubusercontent.com/chris-page-gov/okf-explorer/main/registry/okf-standards.json) identify the core and historical profiles.

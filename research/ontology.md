# GCA procurement ontology and controlled vocabulary

Research cut-off 3 December 2026. This domain warm-up precedes the first local bundle. It covers how the Government Commercial Agency (GCA) sets up commercial agreements and how public sector organisations use them, award contracts and manage delivery. It also describes procurement routes that a buyer may consider alongside a framework.

## Authority and vocabulary

Use legislation for legal definitions, the Cabinet Office's Procurement Pathway for the lifecycle, and GovS 008 for central government commercial practice. Use GCA's glossary and agreement documents for GCA labels, customer-facing dates and agreement-specific instructions. Use Find a Tender for publication events, notice identifiers, process identifiers and codes it actually reports. An agreement web page cannot establish which notices a buyer has published or whether a particular buyer is eligible.

- [Procurement Act 2023](https://www.legislation.gov.uk/ukpga/2023/54/contents) and [Procurement Regulations 2024](https://www.legislation.gov.uk/uksi/2024/692/contents)
- [Procurement Pathway lifecycle](https://www.procurementpathway.civilservice.gov.uk/lifecycle/) and [GovS 008 Commercial](https://www.gov.uk/government/publications/government-functional-standard-govs-008-commercial-and-commercial-continuous-improvement-assessment-framework)
- [GCA glossary](https://www.gca.gov.uk/glossary), [buyer guidance](https://www.gca.gov.uk/how-to-buy/frameworks) and [supplier guidance](https://www.gca.gov.uk/how-to-supply)
- [Find a Tender OCDS publication](https://www.gov.uk/government/publications/open-contracting) and [OCDS 1.1.5 codelists](https://standard.open-contracting.org/latest/en/schema/codelists/)

Use **Plan, Define, Procure and Manage** as the primary navigation. The Procurement Pathway gives Plan its own stage. GovS 008 version 2.2 presents Define, Procure and Manage and shows re-procurement feeding into the next cycle. Use OCDS stages for data translation, with planning spanning parts of Plan and Define, tender and award appearing during Procure, contract formation and mobilisation bridging Procure and Manage, and implementation mostly aligned with Manage. These are partial correspondences. Some activities overlap, iterate or depend on the route.

## Alternatives assessed

| Vocabulary or standard | Decision |
| --- | --- |
| Procurement Pathway and GovS 008 | Primary UK lifecycle and practice references. Preserve each publisher's stage definitions. |
| Procurement Act 2023 and earlier regimes | Retain source-native rules and terminology, together with the relevant jurisdiction, date and contract context. |
| GCA glossary | Primary operational vocabulary for GCA. Preserve source spellings and section anchors. Give distinct meanings separate identifiers. |
| OCDS 1.1.5 | Source-native Find a Tender interchange. Preserve OCID, release IDs, codes and source fields where available. A local KB graph makes no OCDS export-conformance claim. |
| Common Procurement Vocabulary (CPV) | An item classification taken from the notice where present. Retain the scheme and exact code. Avoid generating codes from agreement titles. |
| EU eProcurement Ontology (ePO) | Reference for cross-border interoperability. The first release includes no formal EU class mapping. |
| SKOS, RDF and PROV-O | SKOS for controlled terms, RDF for resource and relationship identities, and PROV-O or Dublin Core Terms for their evidence. |
| OKF 0.3 and YAML-LD | Markdown is the concept source. The local GCA semantic profile projects YAML-LD 1.0 Basic against the 29 November 2026 W3C Working Draft, with JSON-LD 1.1 and RDF outputs. |

[eProcurement Ontology](https://docs.ted.europa.eu/epo-home/index.html) · [Official CPV](https://single-market-economy.ec.europa.eu/single-market/public-procurement/digital-procurement/common-procurement-vocabulary_en) · [SKOS Reference](https://www.w3.org/TR/skos-reference/) · [YAML-LD Working Draft](https://www.w3.org/TR/2026/WD-yaml-ld-10-20261129/)

## Identities, links and dates

An RM number identifies a GCA catalogue agreement. A lot is scoped to its framework and edition. A customer call-off belongs to its own contracting process. Link a Find a Tender notice or process to an agreement only when a source names the identifier or the agreement itself explicitly links it. Preserve award and contract identifiers and notice/release IDs in their source scopes. A generic organisation can play different roles in different procurements. A supplier listed on a framework has a different relationship from a supplier that won a call-off.

Track published start, contract end, expected publication, buyer go-live, notice publication and observation separately. A date conflict is a recorded observation until the publisher resolves it. Keep customer eligibility, lot coverage, buying route, jurisdiction and regulatory regime as distinct facts. A match on terms such as “framework agreement” or “direct award” alone is insufficient. In particular, GCA's sponsorship framework document and a commercial framework have different purposes, and a public contract awarded without competition under a framework follows a different route from a direct award under sections 41 or 43.

The source pack retains locators, observed responses, document titles and a bounded public inventory. Guidance can explain routes and conditions. It cannot establish facts about an individual procurement without an agreement document, buyer record or matching notice. Authored summaries are dated and independently attributed.

## Catalogue facets

The seven facets cover catalogue lifecycle, instrument, procurement regime, GCA pillar, GCA category, supplier admission model and evidence coverage. The GCA search supplies source status, type, regime and market categories. Use the workbook classification for planning where the search type is `TBC` or no search row exists. Preserve both source labels. A generic workbook framework has unspecified subtype. GCA categories sit beneath source-evidenced pillars. Keep wider workbook labels visible where they do not match a GCA search category. The facet profile records the two explicit label normalisations.

Supplier admission describes the instrument model. Open framework schemes can use successive frameworks. Closed and legacy frameworks have fixed membership for the relevant framework. Dynamic purchasing systems and dynamic markets permit ongoing qualification under their respective rules. Application windows and eligibility depend on the specific agreement. The lifecycle facet also distinguishes an expiry reported in a change notice, an old historical source with no current status, and a partner's live or upcoming listing.

Use RM numbers for identified records and separate local plan identifiers for rows with `TBC`. Keep catalogue dates, buyer go-live, planned procurement dates, partner dates and actual notice events in their individual fields. A forecast route or CPV cell describes a plan and is retained with its source wording. It carries no implication about how a buyer can make a call-off. [Facet profile](framework-facets.yaml) · [Reconciliation coverage](coverage.md) · [GCA buyer guidance](https://www.gca.gov.uk/how-to-buy/frameworks)

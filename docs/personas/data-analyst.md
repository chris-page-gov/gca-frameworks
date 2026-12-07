# Commercial procurement analyst

Builds reproducible analyses of framework availability, changes and evidence quality, using the declared route and provenance fields. Starts with a reporting question and a stated reference date. Uses machine-readable fields for repeatable counts and checks examples against the human-readable records.

Research sources include [GovS 008 Commercial](https://www.gov.uk/government/publications/government-functional-standard-govs-008-commercial-and-commercial-continuous-improvement-assessment-framework/government-functional-standard-govs-008-commercial-html), [Cabinet Office open contracting publication](https://www.gov.uk/government/publications/open-contracting), [Cabinet Office central digital platform guidance](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-central-digital-platform-and-publication-of-information-html).

[Persona index and tool guide](index.md)

## 1. Count frameworks by lifecycle

**Stage** · Portfolio and evidence

**User story** · I need to count the frameworks shown in the snapshot so decision-makers can understand the visible portfolio and its limits.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Set and verify the scope | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Use the Frameworks view and inspect the Lifecycle facet before testing the All catalogue agreements denominator. [GCA framework inventory](../../source/frameworks/index.md), [Catalogue lifecycle](../../source/frameworks/facets/lifecycle/index.md) |
| 2 | Count the dataset precisely | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Count distinct route values with framework true, then group by the lifecycle memberships and record the observation date. [GCA framework inventory](../../source/frameworks/index.md), [Catalogue lifecycle](../../source/frameworks/facets/lifecycle/index.md) |
| 3 | Explain the category meanings | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the lifecycle and evidence indexes and record how records are classified from differing publisher evidence. [Catalogue lifecycle](../../source/frameworks/facets/lifecycle/index.md), [Evidence coverage](../../source/frameworks/facets/evidence/index.md) |
| 4 | Check an exclusion | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Inspect RM6219 in the source-aligned facet table and confirm its framework flag and instrument before leaving it out of the framework count. [RM6219 Learning and Training Services DPS](../../source/agreements/rm6219.md) |
| 5 | Make the count reproducible | [Manifest](index.md#tool-guide)<br>Pin the artefact and its digest | Record the manifest's snapshot, observation date and facet JSON digest alongside the counting rule and cited index. [GCA framework inventory](../../source/frameworks/index.md) |

**Done when** · A reproducible count records the date, filter, distinct record key and totals with a stated denominator.

## 2. Build a category and admission comparison

**Stage** · Portfolio and evidence

**User story** · I need to compare admission and instrument patterns across categories so the commercial team can investigate supplier access questions.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Inspect the practical facet combinations | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Combine a relevant Category and Supplier admission model filter and open two matching record examples. [GCA category](../../source/frameworks/facets/category/index.md), [Supplier admission model](../../source/frameworks/facets/admission_model/index.md) |
| 2 | Retrieve the facet definitions | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read Instrument and Supplier admission model and record which concept describes the purchasing arrangement and which describes entry. [Agreement type](../../source/frameworks/facets/instrument/index.md), [Supplier admission model](../../source/frameworks/facets/admission_model/index.md) |
| 3 | Create consistent grouping keys | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Use the dimension slugs and route as the record key and report how missing or multiple memberships affect results. [GCA category](../../source/frameworks/facets/category/index.md), [Supplier admission model](../../source/frameworks/facets/admission_model/index.md) |
| 4 | Check one mapping across projections | [RDF](index.md#tool-guide)<br>Query machine-readable assertions | For RM6382 and RM6383, compare the agreement term edges and evidence in RDF with the associated facet values. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md) |
| 5 | Document limits to interpretation | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the Evidence facet and carry its sourcing explanation into the analysis notes. [Evidence coverage](../../source/frameworks/facets/evidence/index.md) |

**Done when** · The comparison retains the exact facet values, filter rule, denominators and unknown bucket.

## 3. Identify apparent changes for review

**Stage** · Portfolio and evidence

**User story** · I need to produce a review queue of changed and upcoming agreements without reporting provisional dates as launches.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Check what the pipeline represents | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open Upcoming agreements and identify the status and planned milestone language. [Upcoming](../../source/guidance/gca/agreements-upcoming.md) [Future pipeline](../../source/terms/future-pipeline.md) |
| 2 | Find date-sensitive examples | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Find RM6369 and RM6383 and record the publisher evidence shown in each row. [RM6369 The Marketplace](../../source/frameworks/rm6369.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md) |
| 3 | Check the date semantics | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the two records and label the Marketplace catalogue and buyer-access dates separately from RM6383's pipeline evidence. [RM6369 The Marketplace](../../source/frameworks/rm6369.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md) |
| 4 | Filter by provenance for review | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Use Evidence facet memberships to establish which rows have programme or historical coverage and retain source URLs for inspection. [Evidence coverage](../../source/frameworks/facets/evidence/index.md) |
| 5 | Verify any event to be reported | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Follow the official links for the selected records and check each event's current publisher status before reporting a change. [RM6369 The Marketplace](../../source/frameworks/rm6369.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md) |

**Done when** · My review queue separates observed and planned events, retains their source and date type, and identifies comparability checks.

## 4. Avoid a false join between records and notices

**Stage** · Portfolio and evidence

**User story** · I need to join public notice evidence to agreement records without converting similar names or missing IDs into matches.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Identify an ambiguous key case | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Open the Marketplace successor row in the data and inspect its missing publisher reference and distinct record route. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md) |
| 2 | Compare issued and provisional identifiers | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Compare the successor with RM6369 and note which identifiers are assigned by the publisher. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md), [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 3 | Use the asserted notice edge as a positive control | [Graph](index.md#tool-guide)<br>Follow qualified relationships | Inspect RM6383 and 020158-2026 and record the predicate and source locator that support the match. [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md), [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 4 | Test the unmatched path | [RDF](index.md#tool-guide)<br>Query machine-readable assertions | Query the qualified notice links and record the result for the successor row as coverage of this snapshot. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md), [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 5 | Record the evidence bounds | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read Notice data and document the difference between agreement, procurement and notice identifier scopes. [Open Contracting Data Standard data on Find a Tender and Contracts Finder](../../source/background/notice-data.md) |

**Done when** · The output records exact link evidence, unmatched records, match method and exceptions for manual review.

## 5. Compare a machine and a human reading

**Stage** · Portfolio and evidence

**User story** · I need to confirm that the catalogue and an analysis script express the same source claim for a reference before I use the output in a report.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Inspect one row and its filters | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Search RM6369 and capture which fields and facets are shown in the catalogue. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 2 | Read the machine row | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Find the corresponding route and preservation of reference, scope and evidence in the facet JSON. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 3 | Check source and qualification | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the Marketplace record and note the source and scope of its access-related dates. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 4 | Read the versioned example | [Packet](index.md#tool-guide)<br>Replay the worked question and evidence | Open the Marketplace question packet and record which sources it includes to support the buyer-access wording. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 5 | Pin the comparison | [Manifest](index.md#tool-guide)<br>Pin the artefact and its digest | Keep the exact package version and artefact hashes for the Markdown, catalogue and structured material compared. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |

**Done when** · A three-way spot check records the displayed result, machine values, underlying evidence and any discrepancy.

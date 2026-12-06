# OKF content and evidence steward

Maintains the authored OKF sources and audits generated projections so readers and agents can reproduce the evidence behind bundle claims. Starts with new publisher evidence, an interpretation issue or a candidate release. Needs to amend the authored source and show how the resulting assertions read across tools.

Research sources include [Explorer standards and public bundle catalogue](https://github.com/chris-page-gov/okf-explorer/blob/main/docs/okf-standards.md), [GCA OKF+ semantic profile](../../research/semantic-profile.md), [GCA buying through frameworks](https://www.gca.gov.uk/how-to-buy/frameworks).

[Persona index and tool guide](index.md)

## 1. Handle a provisional framework reference

**Stage** · Portfolio and evidence

**User story** · I need to ingest a programme row with no confirmed framework reference and keep its route stable until stronger evidence arrives.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Find the source row | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Inspect Marketplace 2 and check its route, framework flag and null reference. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md) |
| 2 | Compare the authored entries | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read Marketplace 2 and RM6369 and identify their distinct publisher descriptions, evidence and status. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md), [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 3 | Review the controlled admission | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the Evidence facet and confirm how programme-only evidence is recorded. [Evidence coverage](../../source/frameworks/facets/evidence/index.md) |
| 4 | Test identifier separation | [RDF](index.md#tool-guide)<br>Query machine-readable assertions | Inspect the two concept identifiers and confirm they identify separate records in the projection. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md), [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 5 | Confirm before reconciliation | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Follow the cited programme and GCA sources to see whether a published identifier now exists and record the observed evidence. [The Marketplace 2](../../source/frameworks/pipeline-30-31-the-marketplace-2.md), [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |

**Done when** · The record preserves its source and provisional identifier, has a documented reconciliation rule and leaves the publisher reference unpopulated pending evidence.

## 2. Correct a date interpretation in an evidence packet

**Stage** · Portfolio and evidence

**User story** · I need to audit a buyer-access answer so a catalogue date cannot be read as operational access.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Find the reader's starting point | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Search RM6369 and capture the lifecycle view from which a reader might infer availability. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 2 | Inspect the underlying claims | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the Marketplace record and write down the source and label attached to each date. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 3 | Check the delivered answer context | [Packet](index.md#tool-guide)<br>Replay the worked question and evidence | Find the dated Marketplace question, evidence boundaries and expected buyer go-live wording in the context packet. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 4 | Replay supported evidence retrieval | [WebMCP](index.md#tool-guide)<br>Retrieve evidence through an agent | Request a new context for the Marketplace access question, read its manifest and cite returned evidence about the two dates. Record hosting or tool gaps if unavailable. [RM6369 The Marketplace](../../source/frameworks/rm6369.md), [Award a contract under a GCA framework](../../source/process/buy-under-framework.md) |
| 5 | Recheck before changing the source | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open the official sources from RM6369 and confirm the latest wording before proposing any evidence-qualified update. [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |

**Done when** · The replay identifies both dates and their meanings, points to the evidence and records any needed correction in the authored content.

## 3. Admit a qualified notice relationship

**Stage** · Portfolio and evidence

**User story** · I need to know what evidence to require for a new framework-to-notice edge so later consumers can replay the link.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Inspect comparable concepts | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read RM6382 and its preliminary market engagement notice and note the independent identifiers for each. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [Preliminary market engagement notice for Purchase of Standard and Specialist Vehicles](../../source/notices/000024-2026.md) |
| 2 | Inspect the model assertion | [Graph](index.md#tool-guide)<br>Follow qualified relationships | Read the known published-notice edge and record how its evidence pointer and scope are expressed. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [Preliminary market engagement notice for Purchase of Standard and Specialist Vehicles](../../source/notices/000024-2026.md) |
| 3 | Review discovery constraints | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read Notice data to determine which fields establish the match and which should be checked separately. [Open Contracting Data Standard data on Find a Tender and Contracts Finder](../../source/background/notice-data.md) |
| 4 | Check the assertion pattern | [RDF](index.md#tool-guide)<br>Query machine-readable assertions | Inspect the same edge in the RDF projection and confirm the relationship evidence can be retrieved with its exact endpoints. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [Preliminary market engagement notice for Purchase of Standard and Specialist Vehicles](../../source/notices/000024-2026.md) |
| 5 | Verify the proposed source match | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Use the current publisher evidence linked from the retained record to identify which exact source fields confirm the relationship. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [Preliminary market engagement notice for Purchase of Standard and Specialist Vehicles](../../source/notices/000024-2026.md) |

**Done when** · An admission record names the subject, predicate, object, official evidence, observation time and qualification or decision to hold.

## 4. Detect stale or incomplete source material

**Stage** · Portfolio and evidence

**User story** · I need to decide whether an apparent change reflects updated publisher evidence, a coverage gap or a classification error.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Find a coverage example | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Use the Evidence facet to find programme and historical records and inspect the different labels applied. [Evidence coverage](../../source/frameworks/facets/evidence/index.md), [RM6244 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6244.md) |
| 2 | Inspect the record source | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open RM6244 and capture the publisher evidence and source observation relevant to its current categorisation. [RM6244 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6244.md) |
| 3 | Check the affected machine fields | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Read the row's route, source and facet values and identify projections the proposed source change would affect. [RM6244 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6244.md) |
| 4 | Check the terminology contract | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the lifecycle and regime facet indexes and record which controlled terms and source decision rules apply. [Catalogue lifecycle](../../source/frameworks/facets/lifecycle/index.md), [Procurement regime](../../source/frameworks/facets/regime/index.md) |
| 5 | Verify the current evidence | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Follow the official link from the record and record current availability, publisher status and date before proposing any change. [RM6244 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6244.md) |

**Done when** · The issue records the dated public evidence, affected facets, classification rationale and proposed source changes.

## 5. Review a bundle candidate for distribution

**Stage** · Portfolio and evidence

**User story** · I need to review the exact package and evidence consumers will receive so the release decision is based on a reproducible candidate.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Identify the candidate | [Manifest](index.md#tool-guide)<br>Pin the artefact and its digest | Read the delivered manifest and record the bundle and facet artefact digests with the observation date. [GCA procurement](../../source/index.md), [GCA framework inventory](../../source/frameworks/index.md) |
| 2 | Test representative navigation | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the root index and source-linked Marketplace walkthrough from the supplied package and check the visible route names and citations. [GCA procurement](../../source/index.md), [Can a council use The Marketplace now?](../../source/walkthrough.md) |
| 3 | Check inventory access | [Catalogue](index.md#tool-guide)<br>Search and combine filters | Open the delivered catalogue, search RM6369 and verify that the linked record is present in the candidate Reader. [GCA framework inventory](../../source/frameworks/index.md), [RM6369 The Marketplace](../../source/frameworks/rm6369.md) |
| 4 | Check representative relationship parity | [RDF](index.md#tool-guide)<br>Query machine-readable assertions | Compare the expected RM6383 notice assertion and source locator across the relationship export and RDF. [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md), [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 5 | Check evidence retrieval from this candidate | [WebMCP](index.md#tool-guide)<br>Retrieve evidence through an agent | Use the available Reader tools to build and read a fresh Marketplace evidence context against the candidate bundle and record whether its citations resolve. [RM6369 The Marketplace](../../source/frameworks/rm6369.md), [Can a council use The Marketplace now?](../../source/walkthrough.md) |

**Done when** · The release handover includes the artefact digests, reference routes, checked surfaces, any tool gaps and the accountable publication decision.

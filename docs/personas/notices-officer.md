# Transparency and notices officer

Looks after publication of procurement information and needs to identify event, authority, identifiers and supporting evidence before using an official platform. Starts with an event reported by a case owner. Needs the event type, relevant publication source and exact identifiers before an authorised colleague uses the publishing system.

Research sources include [Cabinet Office central digital platform guidance](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-central-digital-platform-and-publication-of-information-html), [Procurement Pathway lifecycle](https://www.procurementpathway.civilservice.gov.uk/lifecycle/), [Cabinet Office contract performance notices](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-manage-phase/guidance-contract-performance-notices-html).

[Persona index and tool guide](index.md)

## 1. Identify the notice for a planning event

**Stage** · Plan

**User story** · I need to tell the case owner which planning notice guidance to use so the team can schedule and evidence publication correctly.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Start with the notice workflow | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open Publish procurement notices and find how the workflow distinguishes the event and the relevant regime. [Publish and trace procurement notices](../../source/process/publish-notices.md) |
| 2 | Compare forward planning events | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read pipeline notice and planned procurement notice guidance and note what facts trigger each decision. [Guidance: Pipeline Notice](../../source/guidance/cabinet-office/plan/guidance-pipeline-notice.md), [Guidance: Planned Procurement Notice](../../source/guidance/cabinet-office/define/guidance-planned-procurement-notice.md) |
| 3 | Check market engagement | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the preliminary market engagement guidance and capture any notice or justification questions the team must address. [Guidance: Preliminary Market Engagement](../../source/guidance/cabinet-office/define/guidance-preliminary-market-engagement.md) |
| 4 | Compare concrete examples | [Graph](index.md#tool-guide)<br>Follow qualified relationships | Follow the linked notice from RM6382 and from RM6383 and label the event actually evidenced in each case. [RM6382 Purchase of Standard and Specialist Vehicles](../../source/frameworks/rm6382.md), [Preliminary market engagement notice for Purchase of Standard and Specialist Vehicles](../../source/notices/000024-2026.md), [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md), [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 5 | Verify the publication decision inputs | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open the official guidance cited for the chosen event and confirm the date, content and applicability questions for the case owner. [Guidance: Pipeline Notice](../../source/guidance/cabinet-office/plan/guidance-pipeline-notice.md), [Guidance: Planned Procurement Notice](../../source/guidance/cabinet-office/define/guidance-planned-procurement-notice.md), [Guidance: Preliminary Market Engagement](../../source/guidance/cabinet-office/define/guidance-preliminary-market-engagement.md) |

**Done when** · The publication record identifies the event, applicable notice guidance, timing inputs and publication owner.

## 2. Prepare the award publication sequence

**Stage** · Procure

**User story** · I need to co-ordinate supplier communication, award and contract details publication so the case team can schedule each action.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Identify the award stage | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open Procure the requirement and locate the handoff from evaluation to award and publication. [Procure, award and mobilise](../../source/process/procure.md) |
| 2 | Find assessment communication duties | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read assessment summaries and record what communications are relevant to the notice sequence. [Guidance: Assessment Summaries](../../source/guidance/cabinet-office/procure/guidance-assessment-summaries.md) |
| 3 | Find award and standstill instructions | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open the award and standstill guidance and list the facts needed to determine whether and when standstill applies. [Guidance: Contract Award Notices and Standstill](../../source/guidance/cabinet-office/procure/guidance-contract-award-notices-and-standstill.md) |
| 4 | Find contract details instructions | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read contract details notices and identify the contract entry, prescribed fields and applicable time window to confirm. [Guidance: Contract Details Notices](../../source/guidance/cabinet-office/procure/guidance-contract-details-notices.md) |
| 5 | Confirm the current source sequence | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open the official award and details guidance from the OKF record and record the version against which the schedule was checked. [Guidance: Contract Award Notices and Standstill](../../source/guidance/cabinet-office/procure/guidance-contract-award-notices-and-standstill.md), [Guidance: Contract Details Notices](../../source/guidance/cabinet-office/procure/guidance-contract-details-notices.md) |

**Done when** · The publication schedule gives the applicable event sequence, communications owner, dates, notice identifiers and submission dependencies.

## 3. Reconcile procurement identifiers

**Stage** · Procure

**User story** · I need to make sure the IDs copied into a notice record refer to the right publication and procurement process.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Understand the identifier fields | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the notice data background entry to identify the roles of framework reference, notice identifier and OCID. [Open Contracting Data Standard data on Find a Tender and Contracts Finder](../../source/background/notice-data.md) |
| 2 | Record the agreement identifier | [Facet JSON](index.md#tool-guide)<br>Use exact structured facet fields | Read the RM6383 row and retain the exact framework reference and record route as the agreement-side key. [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md) |
| 3 | Check the asserted relationship | [Graph](index.md#tool-guide)<br>Follow qualified relationships | Follow RM6383 to its pipeline notice and record the link's direction and evidence. [RM6383 Payment Solutions 3](../../source/frameworks/rm6383.md), [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 4 | Inspect the actual notice record | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open notice 020158-2026 and record which identifier fields the bundle includes and which require a publisher check. [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |
| 5 | Check the publisher's identifiers | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open Find a Tender from the notice record and capture the displayed notice identifier and process identifier if present. [Pipeline notice for Payment Solutions 3](../../source/notices/020158-2026.md) |

**Done when** · My crosswalk records the source field and exact identifier for the framework, individual notice and process where published.

## 4. Review publication fields and sensitive material

**Stage** · Procure

**User story** · I need to prepare the public fields for a contract details notice and flag information requiring authorised review.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Locate the publication decision | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open Publish procurement notices and identify the decision point for evidence checks before using the publication system. [Publish and trace procurement notices](../../source/process/publish-notices.md) |
| 2 | Identify expected fields and documents | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the contract details notices entry and locate the checks for document publication and relevant exceptions. [Guidance: Contract Details Notices](../../source/guidance/cabinet-office/procure/guidance-contract-details-notices.md) |
| 3 | Check the platform's publication scope | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read the central digital platform entry and identify the guidance governing access and published information. [Guidance: Central Digital Platform and Publication of Information](../../source/guidance/cabinet-office/procure/guidance-central-digital-platform-and-publication-of-information.md) |
| 4 | Understand the output boundary | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open notice data and record which fields the OKF captures from public notices and which must come from case records or official systems. [Open Contracting Data Standard data on Find a Tender and Contracts Finder](../../source/background/notice-data.md) |
| 5 | Check the official publication wording | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open the current official sources cited by the OKF and record the rules the authorised reviewer should check against the draft. [Guidance: Contract Details Notices](../../source/guidance/cabinet-office/procure/guidance-contract-details-notices.md), [Guidance: Central Digital Platform and Publication of Information](../../source/guidance/cabinet-office/procure/guidance-central-digital-platform-and-publication-of-information.md) |

**Done when** · The checklist names the applicable fields and documents, redaction or withholding decisions to review and the accountable reviewer.

## 5. Identify a post-award reporting event

**Stage** · Manage

**User story** · I need to distinguish performance, modification and termination events so the contract manager knows which publication decision to document.

| Step | Aim | Tool and reason | Interaction with the OKF |
| --- | --- | --- | --- |
| 1 | Locate the contract event | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open Manage the contract and list the facts the contract team should provide for the publication decision. [Manage delivery and close the contract](../../source/process/manage.md) |
| 2 | Check the performance trigger | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open contract performance notices and record the contract and event attributes needed to determine applicability. [Guidance: Contract Performance Notices](../../source/guidance/cabinet-office/manage/guidance-contract-performance-notices.md) |
| 3 | Check modification and termination | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Open contract modifications and contract termination and compare the publication questions for each event. [Guidance: Contract Modifications](../../source/guidance/cabinet-office/manage/guidance-contract-modifications.md), [Guidance: Contract Termination](../../source/guidance/cabinet-office/manage/guidance-contract-termination.md) |
| 4 | Find the pathway for recording publication | [Reader](index.md#tool-guide)<br>Read definitions and linked evidence | Read Publish procurement notices to identify the evidence fields for any notice in the case log. [Publish and trace procurement notices](../../source/process/publish-notices.md) |
| 5 | Verify the relevant official requirement | [Publisher](index.md#tool-guide)<br>Verify against the linked primary source | Open the source for the particular post-award event and capture its current publication guidance in the log. [Guidance: Contract Performance Notices](../../source/guidance/cabinet-office/manage/guidance-contract-performance-notices.md), [Guidance: Contract Modifications](../../source/guidance/cabinet-office/manage/guidance-contract-modifications.md), [Guidance: Contract Termination](../../source/guidance/cabinet-office/manage/guidance-contract-termination.md) |

**Done when** · The case log records the event, source guidance, trigger facts, timing owner and decision on whether a notice applies.

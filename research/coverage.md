# Source coverage on 3 December 2026

| Collection | Declared denominator | Included in this snapshot |
| --- | --- | --- |
| GCA agreement search | 94 live, 160 expired and 26 upcoming entries across 15 numbered search responses | All 280 source identities. The 149 agreement detail routes in the GCA sitemap were all matched. |
| GCA commercial pipeline workbook | 84 data rows in the 30 November 2026 issue | 32 RM references and 52 planning entries whose reference is to be confirmed. Twenty-five RM references also appear in the search. |
| Crown Commercial Service agreement summary | 78 rows in the 4 June 2018 GOV.UK attachment | All rows. Twenty-eight are outside the GCA search and pipeline union. Twenty-three older instruments were independently corroborated as frameworks. |
| GCA monthly agreement changes | 40 posts discovered from 37 accessible archive index pages | 239 explicit award, extension and expiry observations covering 152 references. Six references were absent from the search and workbooks. |
| NHS Workforce Alliance | Ten references in its public framework portfolio | All ten matched by reference. Three required additional records. The portfolio includes a dynamic purchasing system already classified by GCA. |
| Cabinet Office Procurement Act 2023 technical guidance | 49 documents across Plan, Define, Procure and Manage | 49 OKF records, 98 official format links and the topic headings from the 49 HTML versions. |
| Government Commercial Function Procurement Pathway | 17 activity pages listed by the sitemap | 17 activity records and 483 distinct catalogue entries across 1,931 document links from those pages. |
| GCA public process and background | The relevant sitemap sections and a topic selection from 197 discoverable archive and sitemap article URLs | 41 process and background entries and 50 procurement guide entries. Where a page could not be opened, its publisher index or sitemap locates the source. |
| Agreement documents and notices | Document accordions on the five worked agreements, with separately evidenced notices | 229 document links and two Find a Tender notices matched to their RM numbers. Other agreements retain available catalogue metadata and lot titles. |

## Reconciled framework inventory

The catalogue contains 375 records. Of these, 325 are frameworks or proposed frameworks, 45 are dynamic purchasing systems or dynamic markets, and five are legacy or change-report records whose type remains unclassified. The framework records comprise 73 shown as live by GCA or a joint delivery partner, 153 expired or reported expired, 23 older frameworks with no current catalogue status and 76 planned or upcoming records. Some plans have a provisional title or reference.

Agreement references are matched case-insensitively, retaining their source form. Dots, Roman suffixes and published lot-like references remain distinct. Fifty-two pipeline rows share the literal placeholder `TBC`. Each receives a separate local plan route keyed by financial year and title. Three such titles also match earlier agreements whose replacement or reopening is described separately in the workbook.

Public sources establish the denominator of each observed collection. The GCA Expired filter and the withdrawn CCS snapshot each retain a historical selection. A lifetime GCA and CCS inventory remains unproven. The 2018 source describes a rolling list then available, and older editions had expired records removed. The earlier archive traversal stopped at HTTP 403 on page 38. The change-report pass reads actual award, extension and expiry sections with explicit RM references at the start of an entry. It excludes prospective dates and has no full notice-history claim.

- [GCA agreement search](https://www.gca.gov.uk/agreements) and [upcoming agreements with the pipeline workbook](https://www.gca.gov.uk/agreements/upcoming)
- [GOV.UK CCS historical listing](https://www.gov.uk/government/publications/crown-commercial-service-agreements) and [GCA archive index](https://www.gca.gov.uk/news)
- [NHS Workforce Alliance portfolio](https://www.workforcealliance.nhs.uk/frameworks/)
- [Frozen search, pipeline and CCS evidence](framework-catalogue-2026-12-03.json), [monthly change observations](agreement-changes-2026-12-03.json) and [reviewed historical and supplementary evidence](legacy-framework-evidence.yaml)

## Sample selection

Use the publisher's default current-agreement pages at [page 1](https://www.gca.gov.uk/agreements), [page 2](https://www.gca.gov.uk/agreements/2), [page 3](https://www.gca.gov.uk/agreements/3), [page 4](https://www.gca.gov.uk/agreements/4) and [page 5](https://www.gca.gov.uk/agreements/5). Match the displayed RM number and rank by displayed start date in descending order. Resolve ties by descending RM identifier and keep both records where the tie is entirely inside the sample. Inspect the five agreement pages to verify that they are frameworks and retain their source-native regime and type labels. This is a catalogue start-date rank observed on the stated date.

| Rank | Framework | Catalogue start | Catalogue end | Type |
| --- | --- | --- | --- | --- |
| 1 | [RM6382 Purchase of Standard and Specialist Vehicles](https://www.gca.gov.uk/agreements/RM6382) | 16 October 2026 | 15 October 2029 | Open |
| 2 | [RM6383 Payment Solutions 3](https://www.gca.gov.uk/agreements/RM6383) | 1 October 2026 | 30 September 2030 | Closed |
| 3 | [RM6369 The Marketplace](https://www.gca.gov.uk/agreements/RM6369) | 1 October 2026 | 30 September 2030 | Closed |
| 4 | [RM6391 Mobile Voice and Data Services 2](https://www.gca.gov.uk/agreements/RM6391) | 17 September 2026 | 16 September 2028 | Closed |
| 5 | [RM6378 Facilities Management and Security Services](https://www.gca.gov.uk/agreements/RM6378) | 19 August 2026 | 18 August 2029 | Open |

GCA lists The Marketplace's expected buyer go-live as 18 January 2027. The Fleet Portal separately advertises a customer launch on 29 November 2026 for RM6382. Keep those dates alongside the catalogue start, with their source and meaning.

## How sources were acquired

The frozen [machine inventory](inventory.json) records request URLs, terminal HTTP outcomes and the hashes and times of retrieved responses. Catalogue rankings use public path pagination. The Cabinet Office collection's GOV.UK Content API lists its four phase publications. Each phase supplies all its attachment URLs. Match HTML and PDF by publisher title within a phase and preserve both attachment IDs and URLs. For the Pathway, read the 17 public activity pages listed in its sitemap and group document-context links by the publisher's category and document slug. Preserve every activity-specific route.

For GCA process and background, retain public sitemap entries in the buying, supplying, social value and about sections, together with selected service, policy and governance landing pages. The archive selection uses publisher series and relevant topic slugs. It excludes unrelated corporate announcements, events, careers, supplier directory profiles and private platforms. The archive pagination stopped at an HTTP 403 on page 38. Some individual guidance pages also returned HTTP 403. Those entries remain source-linked discovery records and the estate-wide guidance denominator remains open. Editorial summaries cite separately readable key pages. Full contract document files and Pathway destination files were linked for inspection without wholesale local redistribution.

Use the two accessible Find a Tender PDF editions as notice evidence. Later notices, the complete procedure-level notice histories and actual downstream call-offs have not been reconciled. The publisher's primary page remains the authority for current information.

## Rebuild and update boundary

The dated evidence freezes each observation. `scripts/materialise_source.py` recreates or checks the inventory-derived Markdown. `scripts/build_bundle.py` builds the Reader projection, catalogue facets, graph and package from Markdown and applies the independent core check. Replay uses only local inputs. A later recapture should produce newly dated evidence with records for sources that changed or could not be retrieved.

# Source coverage on 3 December 2026

| Collection | Declared denominator | Included in this snapshot |
| --- | --- | --- |
| GCA current agreement search | 94 entries across five default, unfiltered, numbered catalogue pages | Start and end dates and regulation labels for all 94. Typed framework records for the first five ranked catalogue entries. |
| Cabinet Office Procurement Act 2023 technical guidance | 49 documents across Plan, Define, Procure and Manage | 49 OKF records, 98 official format links and the topic headings from the 49 HTML versions. |
| Government Commercial Function Procurement Pathway | 17 activity pages listed by the sitemap | 17 activity records and 483 distinct catalogue entries across 1,931 document links from those pages. |
| GCA public process and background | The relevant sitemap sections and a topic selection from 197 discoverable archive and sitemap article URLs | 41 process and background entries and 50 procurement guide entries. Where a page could not be opened, its publisher index or sitemap locates the source. |
| Agreement documents and notices | Document accordions exposed by the five sampled agreement pages, with separately evidenced notices | 229 document links and two Find a Tender notices matched to their published RM numbers. |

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

The source inventory freezes this observation. `scripts/materialise_source.py` recreates or checks the inventory-derived Markdown. `scripts/build_bundle.py` builds the Reader projection, graph and package from Markdown and applies the independent core check. Replay uses only local inputs. A later recapture should produce a newly dated inventory with records for sources that changed or could not be retrieved.

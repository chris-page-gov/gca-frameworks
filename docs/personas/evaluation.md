# Live procurement persona evaluation

Evaluated on 7 December 2026 using the public GCA procurement OKF+ 0.2.0 bundle. The 75 stories and all 375 steps were exercised with the named tools. [Step-by-step receipts](evaluation-results.json)

## Results

| Unit | Baseline works | Baseline partial | Baseline blocked | After fixes works | After fixes partial | After fixes blocked |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Stories | 15 | 58 | 2 | 24 | 51 | 0 |
| Interactions | 290 | 83 | 2 | 320 | 55 | 0 |

**Works** means the public evidence step supplies what the interaction needs. **Partial** means the route opens but some required detail or verification remains. **Blocked** means the named action cannot yield evidence. A story inherits the most limiting step. The results cover the public evidence journey. Signed contracts, registrations, buyer access, legal applicability and approvals require the responsible organisation.

The 55 partial steps include 49 Publisher checks that still need case-specific evidence or a decision and six Reader steps that need more detail from the primary publisher.

## Method and fixes

- Chrome opened 92 distinct Reader routes and 21 Graph selections. The seven index routes used the pinned Markdown. Directed assertions were compared with the live relationship JSON. The six RDF steps queried the live N-Quads graph.
- All 39 catalogue steps ran browser queries and facets. The three visible gaps were regime, admission and evidence labels, direct Reader links, and missing hosted Markdown citation routes. The fixes exposed the requested fields, joined each result to its Reader record and published the 1,115 checksummed Markdown paths. All 117 citation paths referenced by the stories returned the expected bytes.
- Publisher checks used 46 distinct public targets for 70 steps. The two Find a Tender notice pages returned 403 in Chrome and were retrieved through the public Publisher HTTP route. The receipts record source reachability separately from the judgement or local evidence that a buyer, supplier or reviewer still needs.
- The other steps used the public facet JSON, manifest and Marketplace packet. The public small Reader descriptor registered WebMCP tools but its context calls failed. The Marketplace walkthrough now offers two native read-only tools for its dated evidence packet. A flagged Chromium session retrieved the four records and both dates and rejected a mismatched context ID.
- The live retest repeated 49 affected interactions. The Reader descriptor remained byte-identical. Baseline source `32020037567b`, fix source `d7744666e213`.

## Story outcomes

| Story | Journey | Baseline | After fixes |
| --- | --- | --- | --- |
| assurance-reviewer-01 | [Review governance over the commercial lifecycle](assurance-reviewer.md#1-review-governance-over-the-commercial-lifecycle) | Partial | Partial |
| assurance-reviewer-02 | [Test an award without new competition](assurance-reviewer.md#2-test-an-award-without-new-competition) | Partial | Partial |
| assurance-reviewer-03 | [Separate framework establishment from a buyer call-off](assurance-reviewer.md#3-separate-framework-establishment-from-a-buyer-call-off) | Partial | Partial |
| assurance-reviewer-04 | [Review the regime evidence for an older agreement](assurance-reviewer.md#4-review-the-regime-evidence-for-an-older-agreement) | Works | Works |
| assurance-reviewer-05 | [Replay a source-linked evidence claim](assurance-reviewer.md#5-replay-a-source-linked-evidence-claim) | Partial | Partial |
| commercial-legal-01 | [Assess a transitional call-off](commercial-legal.md#1-assess-a-transitional-call-off) | Partial | Works |
| commercial-legal-02 | [Check a devolved buyer's route](commercial-legal.md#2-check-a-devolved-buyers-route) | Partial | Partial |
| commercial-legal-03 | [Distinguish awards made without a competition](commercial-legal.md#3-distinguish-awards-made-without-a-competition) | Works | Works |
| commercial-legal-04 | [Check valuation and threshold applicability](commercial-legal.md#4-check-valuation-and-threshold-applicability) | Works | Works |
| commercial-legal-05 | [Advise on a late change and award challenge](commercial-legal.md#5-advise-on-a-late-change-and-award-challenge) | Partial | Partial |
| contract-manager-01 | [Set up contract controls](contract-manager.md#1-set-up-contract-controls) | Partial | Partial |
| contract-manager-02 | [Resolve an invoice against accepted delivery](contract-manager.md#2-resolve-an-invoice-against-accepted-delivery) | Partial | Partial |
| contract-manager-03 | [Review underperformance and reporting](contract-manager.md#3-review-underperformance-and-reporting) | Partial | Partial |
| contract-manager-04 | [Assess a proposed change or extension](contract-manager.md#4-assess-a-proposed-change-or-extension) | Partial | Partial |
| contract-manager-05 | [Prepare exit and re-procurement](contract-manager.md#5-prepare-exit-and-re-procurement) | Partial | Partial |
| data-analyst-01 | [Count frameworks by lifecycle](data-analyst.md#1-count-frameworks-by-lifecycle) | Works | Works |
| data-analyst-02 | [Build a category and admission comparison](data-analyst.md#2-build-a-category-and-admission-comparison) | Partial | Works |
| data-analyst-03 | [Identify apparent changes for review](data-analyst.md#3-identify-apparent-changes-for-review) | Partial | Partial |
| data-analyst-04 | [Avoid a false join between records and notices](data-analyst.md#4-avoid-a-false-join-between-records-and-notices) | Works | Works |
| data-analyst-05 | [Compare a machine and a human reading](data-analyst.md#5-compare-a-machine-and-a-human-reading) | Works | Works |
| finance-approver-01 | [Set the financial approval questions](finance-approver.md#1-set-the-financial-approval-questions) | Partial | Partial |
| finance-approver-02 | [Check the whole-life cost estimate](finance-approver.md#2-check-the-whole-life-cost-estimate) | Partial | Partial |
| finance-approver-03 | [Review route-dependent pricing evidence](finance-approver.md#3-review-route-dependent-pricing-evidence) | Partial | Partial |
| finance-approver-04 | [Review a recommendation before commitment](finance-approver.md#4-review-a-recommendation-before-commitment) | Partial | Partial |
| finance-approver-05 | [Check payment and reporting controls](finance-approver.md#5-check-payment-and-reporting-controls) | Partial | Partial |
| first-time-supplier-01 | [Decide which opportunities to track](first-time-supplier.md#1-decide-which-opportunities-to-track) | Partial | Partial |
| first-time-supplier-02 | [Check whether I can join an agreement](first-time-supplier.md#2-check-whether-i-can-join-an-agreement) | Partial | Partial |
| first-time-supplier-03 | [Prepare supplier information](first-time-supplier.md#3-prepare-supplier-information) | Partial | Partial |
| first-time-supplier-04 | [Decide if a bid is worth the effort](first-time-supplier.md#4-decide-if-a-bid-is-worth-the-effort) | Partial | Works |
| first-time-supplier-05 | [Find where clarifications and changes appear](first-time-supplier.md#5-find-where-clarifications-and-changes-appear) | Partial | Partial |
| framework-manager-01 | [Plan a successor agreement](framework-manager.md#1-plan-a-successor-agreement) | Partial | Works |
| framework-manager-02 | [Choose an instrument and admission design](framework-manager.md#2-choose-an-instrument-and-admission-design) | Partial | Partial |
| framework-manager-03 | [Explain a lotting decision](framework-manager.md#3-explain-a-lotting-decision) | Partial | Works |
| framework-manager-04 | [Prepare launch wording for an agreement](framework-manager.md#4-prepare-launch-wording-for-an-agreement) | Partial | Partial |
| framework-manager-05 | [Reconcile an agreement with its earlier pipeline notice](framework-manager.md#5-reconcile-an-agreement-with-its-earlier-pipeline-notice) | Partial | Works |
| local-buyer-01 | [Find a route for standard purchases](local-buyer.md#1-find-a-route-for-standard-purchases) | Partial | Partial |
| local-buyer-02 | [Check whether The Marketplace is ready](local-buyer.md#2-check-whether-the-marketplace-is-ready) | Works | Works |
| local-buyer-03 | [Choose the vocabulary for the permitted route](local-buyer.md#3-choose-the-vocabulary-for-the-permitted-route) | Works | Works |
| local-buyer-04 | [Find the correct buying portal](local-buyer.md#4-find-the-correct-buying-portal) | Partial | Partial |
| local-buyer-05 | [Make sense of an expired listing](local-buyer.md#5-make-sense-of-an-expired-listing) | Partial | Partial |
| notices-officer-01 | [Identify the notice for a planning event](notices-officer.md#1-identify-the-notice-for-a-planning-event) | Partial | Partial |
| notices-officer-02 | [Prepare the award publication sequence](notices-officer.md#2-prepare-the-award-publication-sequence) | Partial | Partial |
| notices-officer-03 | [Reconcile procurement identifiers](notices-officer.md#3-reconcile-procurement-identifiers) | Partial | Partial |
| notices-officer-04 | [Review publication fields and sensitive material](notices-officer.md#4-review-publication-fields-and-sensitive-material) | Works | Works |
| notices-officer-05 | [Identify a post-award reporting event](notices-officer.md#5-identify-a-post-award-reporting-event) | Partial | Partial |
| okf-steward-01 | [Handle a provisional framework reference](okf-steward.md#1-handle-a-provisional-framework-reference) | Partial | Partial |
| okf-steward-02 | [Correct a date interpretation in an evidence packet](okf-steward.md#2-correct-a-date-interpretation-in-an-evidence-packet) | Blocked | Partial |
| okf-steward-03 | [Admit a qualified notice relationship](okf-steward.md#3-admit-a-qualified-notice-relationship) | Partial | Partial |
| okf-steward-04 | [Detect stale or incomplete source material](okf-steward.md#4-detect-stale-or-incomplete-source-material) | Works | Works |
| okf-steward-05 | [Review a bundle candidate for distribution](okf-steward.md#5-review-a-bundle-candidate-for-distribution) | Blocked | Works |
| procurement-lead-01 | [Design early market engagement](procurement-lead.md#1-design-early-market-engagement) | Works | Works |
| procurement-lead-02 | [Choose the applicable procedure](procurement-lead.md#2-choose-the-applicable-procedure) | Partial | Works |
| procurement-lead-03 | [Draft a fair evaluation plan](procurement-lead.md#3-draft-a-fair-evaluation-plan) | Partial | Partial |
| procurement-lead-04 | [Build the award hand-off](procurement-lead.md#4-build-the-award-hand-off) | Works | Works |
| procurement-lead-05 | [Handle a proposed change while bidding is open](procurement-lead.md#5-handle-a-proposed-change-while-bidding-is-open) | Partial | Partial |
| public-scrutiny-01 | [Trace a public claim about a planned agreement](public-scrutiny.md#1-trace-a-public-claim-about-a-planned-agreement) | Partial | Partial |
| public-scrutiny-02 | [Check a claim about when buyers could use an agreement](public-scrutiny.md#2-check-a-claim-about-when-buyers-could-use-an-agreement) | Works | Works |
| public-scrutiny-03 | [Investigate a reported spend figure](public-scrutiny.md#3-investigate-a-reported-spend-figure) | Partial | Partial |
| public-scrutiny-04 | [Verify a claim that an old agreement stayed open](public-scrutiny.md#4-verify-a-claim-that-an-old-agreement-stayed-open) | Partial | Partial |
| public-scrutiny-05 | [Write a specific request for missing contract evidence](public-scrutiny.md#5-write-a-specific-request-for-missing-contract-evidence) | Partial | Partial |
| service-owner-01 | [Frame a service need](service-owner.md#1-frame-a-service-need) | Works | Works |
| service-owner-02 | [Compare ways to deliver the service](service-owner.md#2-compare-ways-to-deliver-the-service) | Partial | Partial |
| service-owner-03 | [Tie a delivery date to evidence](service-owner.md#3-tie-a-delivery-date-to-evidence) | Works | Works |
| service-owner-04 | [Set acceptance and benefits measures](service-owner.md#4-set-acceptance-and-benefits-measures) | Partial | Partial |
| service-owner-05 | [Decide when to begin re-procurement](service-owner.md#5-decide-when-to-begin-re-procurement) | Partial | Partial |
| social-value-lead-01 | [Find the relevant social value policy](social-value-lead.md#1-find-the-relevant-social-value-policy) | Partial | Partial |
| social-value-lead-02 | [Design an accessible opportunity](social-value-lead.md#2-design-an-accessible-opportunity) | Partial | Partial |
| social-value-lead-03 | [Specify a measurable award criterion](social-value-lead.md#3-specify-a-measurable-award-criterion) | Partial | Partial |
| social-value-lead-04 | [Keep carbon and modern slavery controls traceable](social-value-lead.md#4-keep-carbon-and-modern-slavery-controls-traceable) | Partial | Partial |
| social-value-lead-05 | [Carry commitments into contract reporting](social-value-lead.md#5-carry-commitments-into-contract-reporting) | Partial | Partial |
| supplier-bid-lead-01 | [Plan bid effort around a pipeline signal](supplier-bid-lead.md#1-plan-bid-effort-around-a-pipeline-signal) | Partial | Partial |
| supplier-bid-lead-02 | [Allocate effort across candidate lots](supplier-bid-lead.md#2-allocate-effort-across-candidate-lots) | Partial | Partial |
| supplier-bid-lead-03 | [Build a bid evidence matrix](supplier-bid-lead.md#3-build-a-bid-evidence-matrix) | Partial | Works |
| supplier-bid-lead-04 | [Review feedback after an unsuccessful bid](supplier-bid-lead.md#4-review-feedback-after-an-unsuccessful-bid) | Partial | Partial |
| supplier-bid-lead-05 | [Hand supplier duties over after award](supplier-bid-lead.md#5-hand-supplier-duties-over-after-award) | Partial | Partial |

# Procurement personas and OKF user stories

Fifteen research-informed personas cover buying, supplying, managing, publishing, scrutiny and bundle stewardship. Each card has five stories. Each story has five sequenced OKF interactions with an aim, a tool choice, linked evidence and a completion criterion. Use the cards as walkthroughs or acceptance scenarios for the 0.2.0 bundle, observed on 3 December 2026. [Research basis and evidence rules](research.md)

[Read the live evaluation of all 75 stories](evaluation.md)

## Find a persona

| Persona | Main job |
| --- | --- |
| [Service owner and budget sponsor](service-owner.md) | Define the need, outcomes and the point to start re-procurement. |
| [Occasional local-authority buyer](local-buyer.md) | Find an agreement and hand the eligibility and route checks to the council team. |
| [Public-sector procurement lead](procurement-lead.md) | Design and run a fair route to market. |
| [GCA category and framework manager](framework-manager.md) | Design, launch and maintain frameworks and successor plans. |
| [Commercial and legal adviser](commercial-legal.md) | Advise on regime, eligibility, route and exceptions. |
| [Finance and delegated approval officer](finance-approver.md) | Check affordability, controls and approvals. |
| [Social value and sustainability lead](social-value-lead.md) | Turn policy and intended outcomes into assessable commitments. |
| [First-time SME or VCSE supplier](first-time-supplier.md) | Find a genuine opportunity, prepare evidence and understand how to apply. |
| [Established supplier bid lead](supplier-bid-lead.md) | Decide whether to bid, manage the tender and learn from the outcome. |
| [Buyer contract manager](contract-manager.md) | Mobilise, monitor, change and renew a contract. |
| [Transparency and notices officer](notices-officer.md) | Determine what needs publishing and verify the evidence for each event. |
| [Commercial procurement analyst](data-analyst.md) | Compare the catalogue and reproduce findings from machine-readable evidence. |
| [Commercial assurance reviewer and internal auditor](assurance-reviewer.md) | Test controls, decisions and the audit trail. |
| [Public scrutiny and investigations researcher](public-scrutiny.md) | Trace a public claim, verify it with the publisher and identify missing evidence. |
| [OKF content and evidence steward](okf-steward.md) | Maintain controlled terms, identifiers, provenance and consistent releases. |

## Tool guide

The [Pages site](https://chris-page-gov.github.io/gca-frameworks/) provides the public Reader and catalogue links and the supporting downloads. A local build writes the same bundle artefacts under `generated/`. [Build instructions](../../README.md#rebuild-locally)

| Tool | Where to use it |
| --- | --- |
| Catalogue | Open `framework-catalogue.html`. Choose **Frameworks** or **All catalogue agreements**, then search or combine facets. |
| Reader | Load `okf-bundle.json` with **File**. Use the linked Markdown for the same concept evidence, and for the root and facet indexes. [OKF Explorer](https://chris-page-gov.github.io/okf-explorer/explore/) |
| Graph | Inspect the linked concepts in Explorer and read qualified assertions and source locators in `okf-relationships.json`. |
| Publisher | Follow the official source link from the OKF record for current terms, notices or platform instructions. Use authorised systems for any submission. |
| Facet JSON | Read `framework-facets.json` for identifiers, facet memberships and source URLs. |
| RDF | Query `okf-bundle.nq` or inspect the equivalent `okf-bundle.yamlld` for semantic assertions and evidence. |
| Packet | Read `ai-context.md` for the dated Marketplace evidence example. [Marketplace walkthrough](../../source/walkthrough.md) |
| WebMCP | Open the [published Marketplace walkthrough](https://chris-page-gov.github.io/gca-frameworks/walkthrough.html) in a compatible Chromium browser. Discover the read-only `gca_marketplace_context` and `gca_read_marketplace_evidence` tools and pass the returned context ID when reading a record. The tools cover the dated worked question. Use the portable packet in other browsers. |
| Manifest | Read `manifest.json` for the snapshot, artefact names and SHA-256 digests. |

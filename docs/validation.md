# Local bundle validation

## Framework inventory candidate 0.2.0

Snapshot `8b363db76c4189ef0cedae0dd732f389624235b4c4f143aec9d76b58d374b260` has 1,082 OKF concepts across 1,115 Markdown files. Its framework catalogue has 375 entries, including 325 frameworks or planned frameworks.

The producer verified all 2,734 qualified assertions and checked the exact relationship and facet memberships against the normalised RDF. The local Chrome catalogue returned seven expired PCR 2006 frameworks, excluded the RM6219 dynamic purchasing system from the framework filter and found it in the all-agreement view. It also found the partner-listed RM6387 open framework and opened the expanded Marketplace walkthrough in the local Reader, with its catalogue start and expected buyer go-live visible.

## Public sample 0.1.0 source checks

The sample's source snapshot is `279e8c4c919ddcd548ecc0a05d1a0c11e1a3b4026736829bd1b56561b0a7cd47`. The Explorer checkout was pinned through the [consumer lock](../research/consumer-lock.json).

| Check | Observation |
| --- | --- |
| Repository foundations | Explorer bootstrap passed on the initial commit. Adoption check passed against the customised publication contract and tracking files. |
| Domain warm-up | The draft Foundry v2 YAML and JSON representations are equivalent and passed the schema, reference and link-denominator checks. |
| OKF core | Explorer's independent source reader checked 723 Markdown files and identified 702 concepts across the bundle. |
| Semantic graph | All 2,062 relationships passed the shared assertion schema and the direct-to-reified RDF equality check. YAML-LD and JSON-LD resolve to the same canonical RDF digest. Explorer's strict semantic reconciler passed without warnings. |
| Explorer browser | Local Explorer loaded the JSON projection. It opened the worked question, followed the link to The Marketplace, displayed both dates and the GCA source, rendered the graph and returned Payment Solutions 3 when searched by RM6383. |
| Evidence access | The package includes a portable evidence packet and RDF graph. The local Explorer reports that its governed Ask OKF context index is absent. AI answers and deployed public routes remain unevaluated. |
| Owner discovery | Read 219 explicitly public default branches with Markdown index inspection. Recovered four truncated listings by walking subtrees. A targeted retry read the one initially inaccessible repository. Zero Markdown indexes remained pending. The local GCA producer was absent from the public owner inventory. |

The process, guidance and framework coverage boundaries are documented in the [coverage report](../research/coverage.md).

## Pages publication

Build and check the bundle in the locked Explorer environment. Run the release verifier from the same environment against the clean, checked source revision. Staging verifies the bundle digests, compares the full Markdown in the portable package with the exact source commit and publishes those citation routes. It renders the persona Markdown from that commit and writes the Pages identity with each persona page's digest. The Marketplace page tools verify the published evidence packet checksum before returning a record. Promote that staged directory to the existing `gh-pages` branch.

```sh
uv run --locked python "$gca_producer/scripts/check_public_preview.py" \
  --source-commit "$(git -C "$gca_producer" rev-parse HEAD)" --stage "$gca_pages_stage"
```

After deployment, compare the public identity and assets with the stage. Verify in a browser that a persona and its source links open, the Marketplace walkthrough still shows both dates, and the public Explorer catalogue opens the same 0.2.0 Reader bundle. The source observation date stays visible through these routes.

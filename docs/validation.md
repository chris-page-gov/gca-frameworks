# Local sample validation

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

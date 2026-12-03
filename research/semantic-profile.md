# GCA procurement semantic profile v1

Identifier `urn:okf:gca-procurement:profile:v1`. Implementation target is OKF 0.3 with YAML-LD 1.0 Basic restricted to the JSON data model, using the W3C Working Draft of 29 November 2026. The graph uses an inline pinned JSON-LD 1.1 context. Source identities are absolute URNs derived from stable Markdown routes. The local identifier is distinct from publisher RM, notice and OCID values.

The profile uses SKOS labels and definitions for glossary concepts, Dublin Core Terms for sources, and PROV-O for evidence on each reified assertion. The producer emits each direct triple and its reification together. Every reification has an explicit authoritative source URL, observation date, derivation, publisher and rights treatment. An RDF type or semantic assertion in this bundle represents the discovery and modelling scope of the bundle.

| Predicate | Meaning |
| --- | --- |
| `usesTerm` | A process or record explicitly uses or identifies a controlled concept. |
| `feedsInto` | A lifecycle activity supplies input to another stage in the model. |
| `partOfStage` | The Procurement Pathway lists the activity under the named stage. |
| `guidanceFor` | A published collection or activity lists a document as guidance for that step. |
| `supportsRoute` | The published framework has a generic framework call-off route, whose conditions still require agreement-level evidence. |
| `hasPublishedNotice` | A published notice explicitly identifies the framework by its RM number. |
| `evidencesStage` | A published notice provides evidence of an event in the named stage. |

Published labels, URL links, source dates and metadata use source-native spellings and identifier forms. Derived types, local graph assertions and example explanations are editorial classifications. A Markdown hyperlink supplies an untyped core reference. Semantic assertions require a declared predicate and designated evidence, while an inferred external identity requires further authority. This profile declares no `owl:sameAs` relationships.

This domain profile has its own vocabulary and uses the shared Bundle Wiki evidence-bearing assertion schema and pinned context, plus Explorer's independent OKF 0.3 core adapter. The W3C YAML-LD document is a Working Draft. The profile does not claim full conformance with the separate Bundle Wiki v2 graph schema.

The catalogue adds seven display and retrieval facets. The Markdown `x-gca-facets` extension binds each record to labelled term codes. The semantic projection declares the facet terms as SKOS concepts with dimension and code and carries each membership as a `catalogueFacet` metadata value. Qualified `usesTerm` relationships continue to point to the separately authored procurement vocabulary. The standalone filter page and the JSON facet artefact carry the same memberships, which the preview verifier compares with the Reader data.

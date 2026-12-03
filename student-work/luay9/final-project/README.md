# Final Project: Meeting & Mandate, an ontology for tracking executive directives

**Luay Assidmi (luay9) · graduate track · v1.0, 3 December 2026**

An ontology, built on BFO and CCO, for the directives (mandates) an executive issues in meetings, the documents that carry them, and the evidence for what is known about them. It lets an analyst supporting the chair answer: *which directives keep coming back, which have slipped, on what authority were they issued, and what exactly does each document say about them, and where?*

**Start here:** [`01-problem.md`](01-problem.md) for the problem, then [`07-evaluation.md`](07-evaluation.md) for what was tested.

## The packet

| # | Required item | File |
|---|---|---|
| 1 | Ontology artifact | [`ontology/meeting-mandate.ttl`](ontology/meeting-mandate.ttl) (OWL 2, Turtle), with the extracted BFO + CCO module [`ontology/cco-module.ttl`](ontology/cco-module.ttl), SHACL shapes [`ontology/shapes.ttl`](ontology/shapes.ttl) and synthetic data [`ontology/test-individuals.ttl`](ontology/test-individuals.ttl). Reasoned merge: [`ontology/meeting-mandate-full.ttl`](ontology/meeting-mandate-full.ttl) |
| 2 | Intelligence-analysis problem statement | [`01-problem.md`](01-problem.md) |
| 3 | Scope statement | [`02-scope.md`](02-scope.md) |
| 4 | Competency questions and analytic uses | [`03-competency-questions.md`](03-competency-questions.md), SPARQL in [`ontology/queries/`](ontology/queries/) |
| 5 | Modelling documentation | [`04-modeling.md`](04-modeling.md): classes, relations, axioms, 14 decisions with the alternatives rejected, a diagram and a worked example |
| 6 | Sources and reused content | [`05-sources.md`](05-sources.md) |
| 7 | Analytic value and limitations | [`06-value-and-limitations.md`](06-value-and-limitations.md) |
| — | Evaluation and validation | [`07-evaluation.md`](07-evaluation.md); how to rebuild and rerun everything: [`ontology/BUILD.md`](ontology/BUILD.md) |
| — | Method and practice (supporting) | [`08-method-and-practice.md`](08-method-and-practice.md): the MVP method behind v1.0, a watch guide for three explainer clips, and how the method lines up with this and other courses |

## What's new since Presentation 2

Presentation 2 ended with three limits. v1.0 addresses two of them and reports honestly on the third:

| Presentation 2 limit | v1.0 |
|---|---|
| "Provenance stops at the document" | **Source excerpts**: document, locator and exact words for every statement (CQ6) |
| "The regression test covers only what the CQs ask" | Two new CQs, a SHACL layer and failure probe 4c. Still true in principle (§6.2) |
| "Synthetic and small" | Still synthetic, by policy. A tracker note (D08) and an Arabic excerpt were added, and the method was exercised separately on a larger Arabic worked example (§8.1) |

Dated status reports also make **slippage** answerable (CQ7). During the build, the reasoner caught one reuse error (CCO `has text value`, decision D10).

## Rebuild

```bash
cd ontology
bash build.sh /path/to/CommonCoreOntologiesMerged.ttl     # ROBOT 1.9.10, Java, Python + rdflib + pyshacl
```

All data is synthetic. No real organisation, person or document appears here.

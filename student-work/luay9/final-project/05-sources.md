# 5. Sources and reused content

## 5.1 Ontology content reused, imported, adapted or aligned

| Source | How it is used | Where |
|---|---|---|
| **BFO 2020** (ISO/IEC 21838-2:2021), via CCO | **Imported** (extracted module). Top-level categories and relations: continuant/occurrent, generically dependent continuant, `has occurrent part`, `has continuant part`, `precedes`, `realizes`, `bearer of`, `is carrier of`. Its disjointness axioms do most of the error-catching | `ontology/cco-module.ttl` |
| **Common Core Ontologies v2.2** (merged file, 2026-08-13) | **Imported** (BOT extraction of 16 classes and 16 relations, giving 52 classes and 34 object properties). Parents of every new class; `has agent`, `has output`, `prescribes`, `designates`, `is about` | `ontology/cco-terms.txt` lists every seed term |
| CCO `has text value` | **Rejected after testing** (deprecated in 2.2; domain is Information Bearing Entity). Replaced by `:exactWords` | `04-modeling.md` D10 |
| **Information Artifact Ontology (IAO)** | **Aligned, not imported**: `skos:exactMatch` / `skos:closeMatch` from Mandate, Meeting Minutes, Official Letter, Meeting Presentation and Mandate Identifier to IAO directive information entity, report, document and identifier | `ontology/meeting-mandate.ttl` |
| **PROV-O** (W3C 2013) | **Aligned**: `evidencedBy skos:closeMatch prov:wasDerivedFrom`. Also the basis of the alternative route compared in D13 | `meeting-mandate.ttl`, `04-modeling.md` |
| **SKOS** (W3C 2009) | Labels and definitions; the mandate status scheme; parked terms (KPI) | throughout |
| **SHACL** (W3C 2017), **SPARQL 1.1** (W3C 2013), **OWL 2** (W3C 2012) | Data shapes, competency-question queries, the ontology language | `shapes.ttl`, `queries/` |

Every term in the `:` namespace (`https://github.com/luay9/meeting-mandate#`) is mine. Every other term keeps its original IRI.

## 5.2 Course readings and how they shaped the model

| Reading | What it contributed |
|---|---|
| Smith, B. (2014). Document acts. In A. Konzelmann Ziv & H. B. Schmid (Eds.), *Institutions, Emotions, and Group Agents* (pp. 19–31). Springer. | The central frame. Directives as acts with deontic effects; the felicity condition (CQ2, D4); identifiers as tracking numbers that link documents (CQ3, D8); each re-issue as a new act (D2) |
| Smith, B., & Ceusters, W. (2015). Aboutness: Towards foundations for the Information Artifact Ontology. *Proceedings of ICBO 2015*. | The `is about` relation behind source excerpts and status reports (D8, D9) |
| Smith, B., et al. (2013). Ontology of information artifacts in the intelligence domain (IAO-Intel). *STIDS 2013*. | Downward population of document types from a typology; coverage decided incrementally by analysts' requests (rule 2 of the extendability loop); the IAO alignment (D6) |
| Smith, B., et al. (2012). Ontology for the intelligence analyst. *CrossTalk*, Nov/Dec 2012. | Why shared, ontology-based semantics matter for integrating intelligence data |
| Mandrick, W., & Smith, B. (2022). Philosophical foundations of intelligence collection and analysis: A defense of ontological realism. *Intelligence and National Security*. | Information trapped in silos; meaning-blind methods can't integrate it (problem statement) |
| Miller, S. (2022). National security intelligence activity: A philosophical analysis. *Intelligence and National Security*. | Intelligence as knowledge serving a decision-maker's purposes (framing the chair's office as consumer) |
| Morosoff, P., Rudnicki, R., Bryant, J., Farrell, R., & Smith, B. (2015). Joint Doctrine Ontology: A benchmark for military information systems interoperability. *STIDS 2015*. | The model for sustained extendability: built incrementally, one publication at a time (enrichment, regimentation, formalization) |
| Sikos, L. F. (2023). Cybersecurity knowledge graphs. *Knowledge and Information Systems*, 65. | A knowledge graph as named graphs, one per source (D14) |
| Donohue, B., Jensen, M., Cox, A. P., & Rudnicki, R. (2018). A common core-based cyber ontology in support of cross-domain situational awareness. *Proc. SPIE 10635*. | Building a domain ontology as a CCO extension, with new terms only where CCO has none |
| Whitesmith, M. (2020). *Cognitive Bias in Intelligence Analysis*. Edinburgh University Press. | Why every analytic answer should carry its evidence (CQ6), and why the ontology records what a source says rather than asserting it as fact (scope) |
| *Falsehoods Programmers Believe About Names* (course reading, week 13) | Identity by identifier, not by label; the same mandate under different names and languages |
| Course lectures: *Design Patterns 101/102*, *Intelligence Analysis Foundations*, *Military Intelligence Part 1* | The pattern method and the definition-testing method (genus and differentia, ⟨T, E⟩ test) used in Presentations 1 and 2 |

## 5.3 Other methods and literature

- Arp, R., Smith, B., & Spear, A. D. (2015). *Building Ontologies with Basic Formal Ontology*. MIT Press. Definitions by genus and differentia; the single-inheritance and realism principles.
- Jensen, M., et al. (2024). The Common Core Ontologies. *arXiv:2404.17758*.
- Grüninger, M., & Fox, M. S. (1995). Methodology for the design and evaluation of ontologies. *IJCAI-95 Workshop on Basic Ontological Issues in Knowledge Sharing*. Competency questions as the scope test.
- Gangemi, A., & Presutti, V. (2009). Ontology design patterns. In *Handbook on Ontologies* (2nd ed.). Springer. The pattern as a reusable unit.
- Talisman, J. (2026). *The Ontology Pipeline*. Technics Publications. The staged method (controlled vocabulary → metadata → taxonomy → thesaurus → ontology → knowledge graph) behind my MVP worked example (`08-method-and-practice.md`). **Only the method is used; no content from the book is reproduced here.**
- Jackson, R. C., et al. (2019). ROBOT: A tool for automating ontology workflows. *BMC Bioinformatics*, 20, 407.
- Glimm, B., Horrocks, I., Motik, B., Stoilos, G., & Wang, Z. (2014). HermiT: An OWL 2 reasoner. *Journal of Automated Reasoning*, 53(3), 245–269.

## 5.4 My own earlier work this builds on

| Work | What it contributed |
|---|---|
| Presentation 1 (v2 deck, 2026-10-17) and course reflections 01–03 | The definitions of *meeting* and *mandate*, the Document Acts reading, the IAO alignment |
| Presentation 2 (v3 deck, 2026-11-11) and reflection 04 | Sustained extendability: the loop, the five rules, D01–D07 |
| Assidmi, L. (2026). *Trapped Knowledge: Can Applied Ontology Rescue What AI Cannot Generate?* Paper for PHI 637 Ontology and AI, UB. | Human-built structure first, language models afterwards to scale; the graph as grounding for AI |
| Ontology Tradecraft course projects (UB, 2026) | ROBOT module extraction, HermiT debugging, SHACL and SPARQL practice |
| *Ontology MVP* worked example and explainer clips (2026, unpublished) | The v1.0 patterns: excerpts with locator and exact words, dated records, the OWL/SHACL split, the W3C-route comparison (`08-method-and-practice.md`) |

## 5.5 Tools

ROBOT 1.9.10 (with HermiT), Java 25, Python 3.11 with rdflib 7.6.0 and pySHACL 0.40.1. The Design Pattern Assistant used in Presentation 1 looked up every CCO term in an index built from CCO v2.2 (`presentation-1/design-pattern-assistant/`).

**AI assistance.** An AI coding assistant helped write the build scripts, queries and drafts of this documentation, under my direction. Every modelling decision is mine, is logged in `04-modeling.md`, and was tested by the reasoner, SHACL or a competency question before it was kept.

## 5.6 Data

All instance data is **synthetic** (Program A). No classified, proprietary, personal or employer-restricted information is included.

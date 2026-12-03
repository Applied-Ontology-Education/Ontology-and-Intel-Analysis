# 8. Method and practice: from the course to a working method

This section shows that the method behind this ontology is **practical**: it can be taught to a team that is not made up of ontologists, and it runs on the kind of documents an executive office actually produces. It also shows how the method lines up with what was taught in this course and in two other courses I took this year.

It is supporting material. The graded ontology is the one in `ontology/`.

## 8.1 The Ontology MVP worked example

Alongside this course I built a **three-week, hand-built "minimum viable" knowledge graph method** for government teams. It follows the six stages of Talisman's *The Ontology Pipeline* (2026): controlled vocabulary, metadata, taxonomy, thesaurus, ontology and knowledge graph. It has a gate at each stage and a worked example to practise on.

- **The worked example** is a fictional steering committee, in **Arabic**, with decks and minutes for three meetings. All organisations, names and figures are invented. It is the same problem as this project: mandates issued in meetings, their due dates and status, and the source of every answer.
- **The method's goal** has two proofs: (1) the graph gives correct answers **with sources**; (2) the model works for **the next document without redesign**. Proof 2 is this project's *sustained extendability*. Proof 1 is what v1.0 adds with CQ6 and CQ7.
- **Everything is done by hand first.** Language models come in afterwards, to scale, with the hand-built graph as the answer key. A planned comparison gives one model session the graph and another the raw documents, and asks both the same questions. This is the argument of my PHI 637 paper put into practice.
- **Standards route.** The worked example uses the W3C route (PROV-O, ORG, Dublin Core, SKOS) by default, and shows the BFO/CCO route side by side. One BFO/CCO step was tested with HermiT: making one individual both a mandate and a meeting is caught as inconsistent. This course's ontology is the full BFO/CCO route, and `04-modeling.md` D13 compares the two.

The MVP's files are **not** in this repository. They are part of a separate, unpublished project.

### What the MVP gave the final project (v1.0)

| MVP practice | Where it now is in this ontology |
|---|---|
| Every answer cites file, locator and exact words | `:SourceExcerpt`, `:locator`, `:exactWords`; CQ6 |
| Each due date and status is its own dated record, never overwritten | `:MandateStatusReport`, `:asOf`, `:dueDate`; CQ7 |
| "Don't fill in missing facts" | Reports from the minutes carry no status, because the minutes give none (D9) |
| OWL for what is always true; SHACL for what the data must contain | `shapes.ttl`, D12, the unsourced-mandate probe |
| Status values in SKOS, not as classes | `:MandateStatusScheme` |
| Arabic and English for every term | Arabic `skos:prefLabel` on every class, checked by the ROBOT report; the Arabic letter excerpt |
| Compare the W3C and BFO/CCO routes before choosing | D13 |

## 8.2 The explainer clips: a watch guide

I made eight short, silent, text-only clips that teach the MVP method to beginners. Three of them show most directly how the method connects to this course. **Total: about 24 minutes.** The clips are not in this repository (the submission guide keeps recordings out of it); they were sent to the instructor by email. Pause whenever you need to. They use the Arabic worked example described above, not Program A.

| Clip | Length | File (sent by email) |
|---|---:|---|
| Chapter 4: Model only what you need | 6:53 | `chapter-4-model.mp4` |
| Chapter 5: Trace every answer | 8:59 | `chapter-5-trace.mp4` |
| Chapter 7: Now use your own topic | 8:27 | `chapter-7-your-topic.mp4` |

### Chapter 4: Model only what you need

| Time | Screen | Course concept |
|---|---|---|
| 1:34–2:04 | Start with the question: CQ1 | Competency questions decide what goes in (Grüninger and Fox; this course's CQ method) |
| 2:04–2:27 | Is it a kind or a particular thing? | Universal vs. particular (BFO; Arp, Smith and Spear) |
| 2:27–2:44 | Keep the history | Dated records, never overwritten (D9) |
| 2:44–3:42 | Reuse existing terms: two options; use one option | Mandate → Prescriptive ICE, Meeting → Act of Meeting in CCO, alongside the W3C route (D13) |
| 3:42–4:06 | A range adds a type | Open-world inference: a range is not a constraint |
| 4:06–4:31 | Mistake: making every rule an OWL rule | The OWL vs. SHACL split (D12) |
| 4:31–5:26 | Test it with a deliberate error; HermiT finds the contradiction | Failure tests that can fail; disjointness doing the work (4a, 4c, D07) |

### Chapter 5: Trace every answer

| Time | Screen | Course concept |
|---|---|---|
| 1:24–1:41 | Use separate graphs | One named graph per source (Sikos; D14) |
| 1:41–3:11 | The mandate, its due date record, then the source | Provenance to the line: the pattern behind CQ6 and CQ7 |
| 3:11–3:25 | Mistake: filling in missing facts | Open world; recording what the source says, not what we assume |
| 3:25–3:50 | The same thing in two files | One entity, many documents: identity across sources (Document Acts, "knowledge by comparison") |
| 4:20–5:19 | Check the data; mistake: checking links in one file | SHACL per graph vs. on the combined graph |
| 5:19–7:10 | Parts of the query; ask the question; compare the results | SPARQL for each CQ, and checking answers against an expected-answer key |

### Chapter 7: Now use your own topic

| Time | Screen | Course concept |
|---|---|---|
| 0:30–1:35 | What to reuse; is your topic suitable? | A reusable design pattern: what transfers and what doesn't |
| 1:46–3:36 | Ask, Agree, Sort, Model, Trace, Test on a new example | The whole method on a second domain in under two minutes |
| 3:36–4:14 | Will something simpler work? | Knowing when *not* to build an ontology |
| 6:38–8:27 | Finish with a decision; then plan the proof of concept | Taking a pattern from an exercise to an organisation |

**Why these three.** Chapter 4 is the ontology layer, and it shows the BFO/CCO option tested with HermiT. Chapter 5 is the evidence layer that v1.0 adds to this project. Chapter 7 shows the pattern applied to a topic it wasn't built for. The other chapters cover vocabulary, taxonomy and project setup, and the introduction summarises Talisman's book. They are available on request.

## 8.3 How the method lines up with the courses

| Practice in this project | Ontology & Intelligence Analysis (this course) | Ontology Tradecraft (UB) | PHI 637 Ontology and AI (UB) |
|---|---|---|---|
| Competency questions first; nothing in without a CQ | Design pattern method; CQ evaluation in the final-project brief | Rubric-driven builds: read the tests before the README | — |
| Definitions by genus and differentia, tested | *Military Intelligence Part 1* definitions method; Presentation 1 ⟨T, E⟩ test | — | — |
| Directives as document acts; authority as a felicity condition | Smith, *Document Acts* (week 3) | — | — |
| Documents vs. carriers; aboutness | IAO-Intel; *Aboutness* (week 3) | — | — |
| Reuse CCO; extract a module, don't import everything | CCO as the intelligence mid-level ontology | `robot extract --method BOT`, never importing full CCO | — |
| Reasoner as a test, with probes designed to fail | Graduate expectation: automated reasoning | HermiT via ROBOT; `explain` for debugging inconsistencies | — |
| SHACL for completeness, SPARQL for answers | — | SPARQL, SHACL and ETL work in the course projects | — |
| Incremental growth, one document at a time | Joint Doctrine Ontology (week 6) | — | — |
| One named graph per source | Sikos, *Cybersecurity Knowledge Graphs* (week 10) | — | — |
| Build by hand first, then let a model scale it, checked against the hand-built graph | Brief: "ontology content used to ground, constrain, or evaluate AI-supported intelligence workflows" | — | *Trapped Knowledge* (my paper): what AI can't generate is the context and structure people supply |
| Teach it to non-ontologists | — | — | The adoption problem: scaling knowledge engineering means more people who can do it |

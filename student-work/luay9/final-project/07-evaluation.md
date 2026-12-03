# 7. Evaluation and validation

Every check below runs from one command, `bash build.sh <CCO merged file>` in [`ontology/`](ontology/). Each result file is committed in `ontology/results/`. Last full run: **2026-12-03, all checks pass**. Step-by-step detail is in [`ontology/BUILD.md`](ontology/BUILD.md).

**Principle: a test has to be able to fail.** For each claim below there is either a negative case in the data (something that must *not* be inferred) or a probe that tries to break the ontology.

## 7.1 Summary

| # | Method (from the brief) | Claim tested | Result |
|---|---|---|---|
| 1 | Running an OWL reasoner; checking consistency | The ontology, CCO module and Program A data are consistent | ✓ HermiT: consistent |
| 2 | Inspecting inferred classifications | Decision meetings are inferred, never asserted | ✓ 0 asserted, 3 inferred (meetings 1, 2, 4); the status briefing (meeting 3) is not classified |
| 3 | Representative test cases (failure probes) | 4a: a mandate that is also a person is impossible | ✓ inconsistent (BFO: independent vs. dependent continuant) |
| 4 | | 4b: a directive by someone with no authority role does not make a decision meeting | ✓ `meeting_x` false |
| 5 | | **4c (v1.0)**: a status report that is also a mandate is impossible | ✓ inconsistent (CCO: Descriptive ⊓ Prescriptive ICE ⊑ ⊥) |
| 6 | Checking whether competency questions can be answered | CQ1–CQ7 return the expected answers | ✓ 7/7 (table 7.2) |
| 7 | Checking whether definitions and axioms support the intended distinctions | Every class has an English definition and an Arabic label; no structural defects | ✓ ROBOT report: 0 errors, 0 warnings, 1 expected info |
| 8 | **SHACL (v1.0)** | The data we hold is complete enough to defend each answer | ✓ conforms |
| 9 | | **SHACL probe**: an unsourced mandate and an undated report pass OWL but fail SHACL | ✓ HermiT consistent; SHACL reports 4 violations |
| 10 | Comparing against source material, one document at a time | Ingesting 8 documents one by one: no new classes, no broken answers, same end state as the one-shot build | ✓ 7 accepted, 1 rejected (D07), 0 regressions, 7/7 CQs equal |
| 11 | Documenting cases the ontology can't yet represent | See `06-value-and-limitations.md` §6.2 | documented |

## 7.2 Competency questions

| CQ | Expected | Rows | Result file |
|---|---|---:|---|
| CQ1 recurrence | M01, M05, M06 re-issued; **not M02** | 3 | `cq1.csv` ✓ |
| CQ2 authority | all 7 mandates by chair 1, in virtue of the authority role | 7 | `cq2.csv` ✓ |
| CQ3 carriers | each mandate in its minutes; M06 v1.1 also in the letter | 8 | `cq3.csv` ✓ |
| CQ4 decision meetings | meetings 1, 2, 4 (2, 2 and 3 mandates); **not meeting 3** | 3 | `cq4.csv` ✓ |
| CQ5 work and objective | a planned act and an objective for each mandate | 7 | `cq5.csv` ✓ |
| **CQ6** provenance to the line | 11 excerpts; M06 v1.1 in English minutes, an **Arabic** letter and the tracker | 11 | `cq6.csv` ✓ |
| **CQ7** slippage | M06 v1.1 *due date moved* (31 Mar → 30 Apr); M05 v1.1 *past due* (15 Mar, open on 2 Apr); **not M01 v1.1** (completed) | 2 | `cq7.csv` ✓ |

The **negative cases** (M02 in CQ1, meeting 3 in CQ4, M01 v1.1 in CQ7) matter as much as the positive ones. A query that returned everything would pass the positive checks and fail these.

## 7.3 Inferred classification

`results/cq4-control-asserted.csv` counts decision meetings in the unreasoned data: **0**. `results/cq4-control-reasoned.csv` counts them after HermiT: **3**. This is the cleanest single piece of evidence that the definition does the work, not the data entry.

## 7.4 Failure probes and what the explanations show

| Probe | Explanation (ROBOT `explain`) | What it proves |
|---|---|---|
| `tests/bad-mandate-person.ttl` (4a) | Mandate ⊑ Process Regulation ⊑ … ⊑ GDC; Person ⊑ … ⊑ independent continuant; disjoint | Information can't be a person |
| `tests/status-is-mandate.ttl` (4c) | Mandate ⊑ Process Regulation ⊑ Prescriptive ICE; Status Report ⊑ Descriptive ICE; disjoint (`results/step8c-explanation.md`) | *Reporting* on a directive is not *issuing* one |
| `documents/D07` (ingest) | `has continuant part` range continuant; Planned Act is an occurrent; disjoint | A directive is not the work it requires |
| `tests/unsourced-mandate.ttl` (SHACL) | HermiT: consistent. SHACL: mandate has no excerpt; report has no as-of date, no evidence, no containing document (`results/shacl-probe-unsourced.txt`) | Open-world OWL can't enforce sourcing; closed-world SHACL can |

**An unplanned result.** The first v1.0 build reused CCO's `has text value` for excerpt text, and HermiT reported the whole ontology inconsistent. The property's domain is Information Bearing Entity, which turned every excerpt into a physical object. The reasoner caught a reuse error that reading the label would not have. The fix is decision D10 in `04-modeling.md`.

## 7.5 Sustained extendability (one document at a time)

`ingest.py` loads the eight documents in order. For each one, it merges it onto the accepted base, reasons with HermiT, rejects it if inconsistent, answers CQ1–CQ7, and checks that every earlier answer still holds.

| Doc | Kind | Status | New OWL classes | CQs answered | Regressions |
|---|---|---|---:|---:|---:|
| D01 minutes, meeting 1 | base | accepted | 0 | 5/7 | — |
| D02 minutes, meeting 2 | depth | accepted | 0 | 5/7 | 0 |
| D03 deck, meeting 3 | breadth | accepted | 0 | 5/7 | 0 |
| D04 minutes, meeting 3 | depth (negative case) | accepted | 0 | 5/7 | 0 |
| D05 minutes, meeting 4 | depth | accepted | 0 | 6/7 (CQ1 now answerable) | 0 |
| D06 letter (Arabic excerpt) | language | accepted | 0 | 6/7 | 0 |
| D07 conflicting status note | — | **rejected** (inconsistent) | | | |
| D08 tracker note (v1.0) | depth | accepted | 0 | **7/7** (CQ7 now answerable) | 0 |

Totals: 75 individuals and 14 labels added, **0 OWL classes minted by any document**, and after D08 all seven CQs return exactly the answers of the one-shot build. Full log: `results/extendability/ingest-log.md`.

On the named graphs (`program-a.trig`):
- **X01**: M06 v1.1 is known from three documents (D05, D06, D08); M01 v1.1 and M05 v1.1 from two.
- **X04**: only M06 v1.1 is *carried* by more than one document (minutes and letter). The tracker *reports on* mandates but doesn't carry them. The difference between carrying a directive and reporting on it is the one test 4c enforces.

## 7.6 What the evaluation does not show

- That the pattern scales. Eight synthetic documents show the mechanism, not performance.
- That the answers are true of the world. They are true of the documents (§6.2).
- That nothing is missed. The regression test protects only what the seven CQs ask.
- That HermiT's consistency means the classes are *right*. Consistency rules out contradictions. The definitions and decision log in `04-modeling.md` are what argue for correctness.

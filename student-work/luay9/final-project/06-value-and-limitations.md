# 6. Analytic value and limitations

## 6.1 How the ontology supports intelligence analysis

| Analytic task | What the ontology does | Evidence |
|---|---|---|
| **Indicators and warning** | Recurrence (CQ1) and slippage (CQ7) are derived from the graph, not remembered by a staff officer. A re-issued or slipping directive surfaces on its own | `results/cq1.csv`, `results/cq7.csv` |
| **Sourcing every judgement** | Any answer can be shown with its document, locator and exact words (CQ6). This answers Whitesmith's concern that analysts' judgements drift from their evidence | `results/cq6.csv` |
| **Corroboration** | The number of documents and excerpts behind each mandate is countable. M06 v1.1 rests on three excerpts in three documents; the others rest on one | `results/extendability/x04-corroboration.csv`, `cq6.csv` |
| **Conflict detection** | A document that contradicts the base, such as one that treats a directive as a task, is rejected before it can corrupt answers (D07) | `results/extendability/after-D07/` |
| **Triage** | Decision meetings are told apart from briefings by what happened in them (CQ4) | `results/cq4.csv` |
| **Cross-language integration** | Arabic and English labels on every class; an Arabic letter and English minutes resolve to one mandate | `cq6.csv` |
| **Disciplined growth** | Each new document is reasoned, SHACL-checked and regression-tested before it is accepted | `results/extendability/ingest-log.md` |
| **Grounding AI-supported analysis** | The sourced graph can be given to a language model in place of raw files. The model then answers from reviewed facts, each traceable to a line, and the same checks can test what it adds | `08-method-and-practice.md` |

## 6.2 Limitations

1. **Small and synthetic.** One programme, eight documents. The counts show that the mechanism works, not that it scales. The pattern was developed against real files, but those can't be published.
2. **Documents are read in by hand.** That is deliberate: the hand-built version is the reference against which automated extraction should be judged. But it means the ontology hasn't yet been tested on extraction errors at volume.
3. **No source reliability or confidence grading.** Corroboration is counted, but every source counts the same. A minutes file and a hallway tracker note are treated alike. An intelligence-grade version needs source and information grading, such as Admiralty-style codes, attached to excerpts.
4. **Reports record what a document says, not what happened.** "Completed" means "the tracker says completed". The ontology can show that two sources disagree, but it doesn't decide which is true.
5. **Time is shallow.** As-of and due dates are data values, not BFO temporal regions, and meeting dates are comments. That is enough for CQ7 but not for questions like "what did we know on date X" (when a fact was learned, as opposed to when it applies).
6. **The regression test is only as strong as the CQs.** A change that breaks nothing the seven questions ask won't be caught. CQ7 is exempt by design, because current-state answers are meant to change.
7. **The Mandate restriction is mostly documentation.** `Mandate ⊑ ∃isOutputOf.(…)` states what a mandate is, but in the test data every mandate already has that link, so the axiom adds no new inferences there.
8. **Status values are minimal.** Only *open* and *completed*. No *cancelled*, *superseded* or *partially done*.
9. **Contradictions between documents are only caught when they are category errors.** Two documents that give different due dates are both kept, which is correct, but a factual conflict such as "completed" against "open" on the same date is not flagged automatically.

## 6.3 Assumptions that constrain its use

- Each mandate has an identifier that documents use consistently. Without one, linking documents falls back on text matching, which the ontology doesn't do.
- A re-issue is a new mandate with a new version. An organisation that edits directives in place would need a different recurrence rule.
- The documents' authors can be trusted to report the dates they state. Deliberate deception is out of scope. The week 13 and 15 readings on lies and secrets show what modelling it would involve.
- The chair's authority is recorded. Where it isn't, CQ2 and CQ4 return nothing rather than a wrong answer.

## 6.4 What a more mature or operational version would need

1. **Run the same loop on a real document series**, inside the organisation, with the same reasoner, SHACL and regression checks. Presentation 2 already committed to this.
2. **Source and information grading** on excerpts, and a CQ that weights corroboration by it.
3. **Conflict CQs**: flag when two excerpts about one mandate disagree on a date or status.
4. **Richer time**: BFO temporal regions for meetings, and a second date for when a fact became known.
5. **LLM-assisted ingestion with the hand-built graph as the answer key.** The model drafts a document's triples; the reasoner, SHACL and regression test accept or reject them; a person reviews the rest. My MVP worked example sets out this comparison, and it is the next step in my own practice.
6. **Governance**: a namespace under the organisation's control, versioned releases, and a change log for every new class.
7. **Contribution upstream**: the Source Excerpt and Status Report pattern is general enough to propose as a CCO extension or an IAO-Intel addition.

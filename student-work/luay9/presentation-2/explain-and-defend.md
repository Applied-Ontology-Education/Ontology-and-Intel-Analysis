# Presentation 2: explain it and defend it

A guide for presenting and defending the *sustained extendability* step. It covers what was done, why, how to say it simply, and how to answer the hard questions.

---

## 1. The idea in one breath

> An office holds a meeting every week. If every deck and set of minutes builds its own little graph, nothing connects. If the ontology has to be redesigned for every new document, nothing is stable. So I made every document go through **the same loop**, which can only **add** to one base: **depth**, **breadth** or **language**. And I **tested** that adding a document never breaks an answer the base already gave.

**The 30-second version, for when someone asks "so what did you do?":**

> Version 0.1 loaded all the test data at once. This time I split it into seven documents, the way it would really arrive: minutes, a deck, more minutes, a letter. I loaded them one at a time. After each one, the reasoner checks the base still makes sense, and the five competency questions are re-run to make sure no earlier answer was lost. Six documents went in with no new classes and no broken answers, and they ended with exactly the same answers as loading everything at once. The seventh had a classic modelling mistake, and the reasoner rejected it.

---

## 2. What I did, step by step (in plain words)

| # | What I did | Why |
|---|---|---|
| 1 | **Started from v0.1.** The pattern was already in OWL and tested (17 Oct). | Extendability needs something stable to extend. |
| 2 | **Named the principle and defined it**, with the same counterexample test I used for *meeting*. | A principle I can't define, I can't defend. The test caught two flaws in my first wording. |
| 3 | **Grounded it in the readings.** JDO is the main model: an ontology built one publication at a time. | So it isn't just my idea: doctrine ontologies are already built this way. |
| 4 | **Split Program A into 7 documents** (D01–D07), each a file of its own, in meeting order. | That's how the data really arrives. |
| 5 | **Wrote one loop** (`ingest.py`) that loads each document onto the base, reasons, re-runs the questions and counts what was added. | "Every new document makes it stronger" becomes something I can measure. |
| 6 | **Planted one bad document** (D07). | A test is only convincing if it can fail. |
| 7 | **Kept one named graph per document**, and wrote four questions that use them (X01, X02, X04, V04). | Provenance: which document said what. |
| 8 | **Put it in the deck** (slides 16–21) and the write-up. | Presentation 2 asks for what was implemented and how it was tested. |

---

## 3. BPMN map A: how this step was built

Read left to right. Each lane is *who* does the work. Circles are start and end events, rounded boxes are tasks, and diamonds are decisions (gateways).

```mermaid
flowchart LR
  subgraph L1["Lane: Me (the steward)"]
    direction LR
    S((Start:<br/>v0.1 built<br/>17 Oct)) --> T1["Name the principle:<br/>every document<br/>adds to one base"]
    T1 --> T2["Write definition v1"]
    T2 --> G1{"Survives the<br/>⟨T, E⟩ counterexamples?"}
    G1 -- "no: document store,<br/>re-issue, negative wording" --> T3["Revise to v2:<br/>one loop · links ·<br/>keeps every earlier answer"]
    T3 --> G1
    G1 -- yes --> T4["Map the readings:<br/>JDO, Semantic Enhancement,<br/>IAO-Intel, C3O, Sikos"]
    T4 --> T5["Split Program A into<br/>D01–D07 (synthetic)<br/>+ plant bad D07"]
    T9["Read the ingest log;<br/>check the numbers"] --> T10["Write up + slides 16–21"]
    T10 --> E(((End:<br/>pushed to fork<br/>11 Nov)))
  end

  subgraph L2["Lane: ingest.py (the loop)"]
    direction LR
    T6["Run the per-document loop<br/>(map B)"] --> T7["Build named graphs<br/>→ program-a.trig"]
    T7 --> T8["Run X01 · X02 · X04 · V04<br/>+ compare to one-shot v0.1"]
  end

  T5 --> T6
  T8 --> T9

  D1[/"Data: documents/D01–D07.ttl<br/>manifest.tsv"/] -.-> T6
  T8 -.-> D2[/"Data: results/extendability/<br/>ingest-log.md, CSVs"/]
```

---

## 4. BPMN map B: what happens to each document

This is the core idea. Every document, whether minutes, a deck or a letter, goes through this loop. **There is only one way in, and two ways to be refused.**

```mermaid
flowchart LR
  subgraph P1["Lane: ingest.py"]
    direction LR
    S((New document<br/>arrives)) --> A1["Merge:<br/>CCO module + pattern<br/>+ every accepted doc<br/>+ the new one"]
  end

  subgraph P2["Lane: HermiT (via ROBOT)"]
    direction LR
    A2["Reason"] --> G1{"Consistent?"}
  end

  subgraph P3["Lane: SPARQL"]
    direction LR
    A3["Re-run CQ1–CQ5<br/>on the snapshot"]
  end

  subgraph P4["Lane: ingest.py (checks)"]
    direction LR
    G2{"Does every<br/>earlier answer<br/>still hold?"}
    A4["Count what it added:<br/>depth · breadth · language<br/>(new OWL classes must be 0)"]
    A5["Accept: becomes part of the base,<br/>its own named graph"]
    R1(((Reject: base stays<br/>as it was)))
    F1(((Fail the build:<br/>regression)))
    E((("Accepted ✓<br/>next document")))
  end

  A1 --> A2
  G1 -- "no (D07)" --> R1
  G1 -- yes --> A3
  A3 --> G2
  G2 -- no --> F1
  G2 -- yes --> A4 --> A5 --> E
```

**The difference between the two refusals:**

- **Inconsistent** means the *document* is wrong, so it is rejected and the base is untouched. That's D07.
- **Regression** means an earlier answer disappeared, so the *build* fails. That would show a modelling problem, and a person has to look at it. It never happened: 0 regressions.

---

## 5. What each document showed

| Doc | What it is | What kind of addition | The point it proves |
|---|---|---|---|
| D01 | Minutes, meeting 1 | **base** | Founds the base: chair, role, 2 mandates. 11 classes used for the first time. |
| D02 | Minutes, meeting 2 | **depth** | 8 of 8 classes reused. Same kinds of thing, more of them. One new word: تكليف. |
| D03 | Deck, meeting 3 | **breadth** | A new branch, the objectives, linked to work already in the base. *KPI* is **parked**: no question needs it, so no class. |
| D04 | Minutes, meeting 3 (a briefing) | **depth**, a negative case | Nothing decided, so the reasoner must **not** call it a decision meeting. It doesn't. |
| D05 | Minutes, meeting 4 | **depth** | 3 re-issues, linked back to D01/D02 acts that are never edited. **CQ1 answers for the first time.** |
| D06 | Follow-up letter | **language** | 5 new labels. Links to M06 v1.1 by its identifier, without pointing at the minutes. |
| D07 | Conflicting status note | **rejected** | Calls a mandate a planned act. HermiT: inconsistent. Base stays at D06. |

**Numbers to remember:** **7** documents · **6** accepted · **1** rejected · **0** new OWL classes · **0** regressions · **14** new labels · **56** individuals added · final answers **identical** to the one-shot v0.1 build.

---

## 6. The decisions, and how to defend each one

Each row has the decision, the reason, and the challenge you're most likely to get, with an answer.

### D1. Define the principle before building it

- **Why:** the course taught me to test definitions with counterexamples, so I did the same here as for *meeting*.
- **Challenge:** *"Isn't this just version control for an ontology?"*
- **Answer:** No. Version control keeps old copies. This *links* each new document into one base and *tests* that old answers survive. A document store passes "add without changing" but fails "links". That's exactly the counterexample that killed my first definition.

### D2. Three kinds of addition: depth, breadth, language

- **Why:** they behave differently. Depth adds individuals, breadth adds a kind of thing, language adds words.
- **Challenge:** *"Why is language separate? Labels are trivial."*
- **Answer:** Labels are where the organization shows how it names its own knowledge. محضر, محضر اجتماع and MoM are one thing; a mandate and a decision are not. That's the thesis of the project: documents expose the organization's language. Keeping labels separate also stops every new word from turning into a new class.

### D3. A new class only when a competency question needs it (*KPI* parked)

- **Why:** IAO-Intel builds coverage incrementally, on request. Otherwise the ontology grows with every word in every deck.
- **Challenge:** *"KPIs are obviously important. Why not model them?"*
- **Answer:** Important to the organization, yes. But no question I've committed to asks about KPIs yet. When one does (for example, "which KPI measures objective X?"), KPI becomes a class under a CCO measurement term. Until then it's a SKOS concept, so the word is captured and nothing is lost.

### D4. Never overwrite: M06 v1.0 stays when v1.1 arrives

- **Why:** *Document Acts*: comparing versions is the knowledge. The fact that it had to be said twice is the signal.
- **Challenge:** *"Won't the graph fill up with stale versions?"*
- **Answer:** They aren't stale. They're the history, and CQ1 only works *because* both versions exist, linked by `precedes`. "Current" is a query, not a deletion.

### D5. One named graph per document

- **Why:** provenance. Sikos describes a knowledge graph as named graphs, one per data source.
- **Challenge:** *"Why not PROV-O, or annotating every triple?"*
- **Answer:** Named graphs are the simplest thing that answers X01, X02 and X04. PROV-O can describe the graphs later (who, when, from what) without changing anything inside them. Page-and-quote provenance per assertion is a stated limit.

### D6. Regression = every earlier answer must still hold

- **Why:** "every earlier answer is kept" is the testable part of my definition.
- **Challenge:** *"OWL is monotonic. Adding facts can't remove conclusions, so isn't this test pointless?"*
- **Answer:** That's the right theory, and it's *why* the test is cheap to pass when the modelling is right. But two things can still break: (1) an inconsistent document, which makes everything entailed, so I reject it first; and (2) queries that aren't monotonic. CQ5 uses `OPTIONAL`: before the deck arrives, the objective is blank. So my check treats "blank became filled" as depth, not breakage. CQ4 uses `COUNT`, so a later document adding a mandate to an old meeting would raise a count and be flagged. That's a known edge, and I can name it.

### D7. Plant a bad document (D07)

- **Why:** a test that can't fail proves nothing.
- **Challenge:** *"Isn't that a toy error?"*
- **Answer:** It's the most common real one: confusing the mandate (an instruction, which is information) with the work it requires (a process). BFO catches it for free. The minutes have M06 as a *continuant part*, so it's a continuant. A Planned Act is a process, so an occurrent. Continuant and occurrent are disjoint. The upper ontology is doing quality control.

### D8. Incremental must equal one-shot

- **Why:** if loading one document at a time gave different answers from loading everything at once, the loop would be lossy.
- **Challenge:** *"Then why not just reload everything every time?"*
- **Answer:** You'd get the same answers, but you'd lose *what each document added* (X02), *which document said what* (X01) and *which facts rest on one source* (X04). The loop is what makes those questions answerable.

### D9. Synthetic data only

- **Why:** the course requires public or synthetic data, and the real files are internal.
- **Challenge:** *"Seven tiny documents prove nothing."*
- **Answer:** They prove the *mechanism*, not a trend. The trend I'd expect on a real file is that the rate of new terms per document falls as the vocabulary matures. That's the next test, and it's in my limits slide.

---

## 7. Where the course readings fit (one line each)

| Reading | The one thing to say |
|---|---|
| **Joint Doctrine Ontology** (week 7) | JDO is built one publication at a time, in three steps: enrichment, then regimentation, then formalization. I treat each meeting document as one publication. **This is the main model.** |
| **Ontology for the Intelligence Analyst** (week 1) | Terms keep their place even when whole new branches are added. One preferred label per type, so new words go to labels, not new classes. |
| **IAO-Intel** (week 3) | Coverage is "determined incrementally", which is why I add a class only when a question asks for it. |
| **Document Acts** (week 3) | Identifiers attach documents to each other. D06 links to M06 v1.1 without pointing at D05. |
| **C3O** (week 11) | Breadth arrives as modules under CCO, never as a parallel hierarchy. |
| **Sikos, Cybersecurity KGs** (week 11) | One named graph per data source. |
| **Falsehoods About Names** (week 13) | Names aren't unique or stable, and neither are an organization's terms. |

---

## 8. Why this is intelligence analysis (if asked)

- **Recurrence is a signal.** A directive issued twice means something wasn't done. CQ1 can only find it when documents are linked across time, and no single document shows it.
- **Source reliability.** X04 separates mandates backed by two documents from those resting on one, which is a confidence measure.
- **Provenance.** X01 answers "how do we know this?" for every mandate.
- **Quality control.** The reasoner rejects contradictory input before it pollutes the picture.

---

## 9. Honest limits (say them before someone else does)

1. **Small and synthetic.** It shows the mechanism, not a trend.
2. **Provenance stops at the document.** Real minutes need a page and a quote for each fact.
3. **The regression test only protects what the five questions ask.** An answer nobody asks for isn't protected. `COUNT` queries can also flag growth as breakage.
4. **The reasoner can't decide language.** Whether تكليف and توجيه are one concept or two is a person's call at the release gate.
5. **Built with an AI assistant**, as with steps 3–5 of the pattern. Every number on the slides comes from running `build.sh`, and anyone can re-run it.

---

## 10. Where to point people

| If they ask… | Show them |
|---|---|
| "Show me the definition" | `presentation-1/course-reflection/04-sustained-extendability.md` |
| "Show me it running" | `final-project/ontology/` → `bash build.sh <CCO file>` (step 7 runs `python ingest.py`) |
| "Show me the results" | `final-project/ontology/results/extendability/ingest-log.md` |
| "Why was D07 rejected?" | `results/extendability/after-D07/explanation.md` |
| "Show me a document" | `final-project/ontology/documents/D05-minutes-meeting-4.ttl`, the clearest depth example |

# 4. Modelling documentation

The ontology is [`ontology/meeting-mandate.ttl`](ontology/meeting-mandate.ttl), version 1.0. It adds **8 classes, 2 object properties and 4 data properties** to an extracted module of BFO and CCO v2.2 (52 classes and 34 object properties, as counted by `robot measure`; `ontology/cco-module.ttl`). Everything else it uses is reused, not re-invented. This document explains the important choices and why they were made. How it was built and tested is in [`ontology/BUILD.md`](ontology/BUILD.md) and [`07-evaluation.md`](07-evaluation.md).

## 4.1 The pattern at a glance

```mermaid
flowchart LR
  subgraph Occurrents
    MTG["Act of Meeting<br/>(⇒ Decision Meeting, inferred)"]
    DEC["Act of Directive Communication"]
    DOC["Act of Official Documentation"]
    WORK["Planned Act"]
  end
  subgraph Information["Information content (GDC)"]
    MAN["Mandate<br/>⊑ Process Regulation"]
    ID["Mandate Identifier"]
    MIN["Meeting Minutes / Official Letter /<br/>Presentation / Report"]
    EX["Source Excerpt (v1.0)"]
    SR["Mandate Status Report (v1.0)<br/>⊑ Descriptive ICE"]
    OBJ["Objective"]
  end
  subgraph Material["Independent continuants"]
    P["Person (chair)"]
    R["Authority Role"]
    F["Information Bearing Entity (file)"]
  end
  MTG -- "has occurrent part" --> DEC
  DEC -- "has agent" --> P
  P -- "bearer of" --> R
  DEC -- "realizes" --> R
  DEC -- "has output" --> MAN
  DEC -- "precedes (re-issue)" --> DEC
  MAN -- "prescribes" --> WORK
  OBJ -- "prescribes" --> WORK
  ID -- "designates" --> MAN
  MIN -- "has continuant part" --> MAN
  MIN -- "has continuant part" --> EX
  EX -- "is about" --> MAN
  SR -- "is about" --> MAN
  SR -- "evidenced by" --> EX
  F -- "is carrier of" --> MIN
  DOC -- "has output" --> F
```

The pattern has three layers that BFO keeps apart: **what happened** (occurrents: the meeting, the deciding, the minuting, the work), **what was said** (generically dependent information content: the mandate, the minutes, the excerpt, the report) and **what it's on** (the file, a material carrier). Most of the modelling errors this ontology catches are confusions between these layers.

## 4.2 Classes

| Class | Parent (CCO/BFO) | Definition (abridged) | Why it exists |
|---|---|---|---|
| **Mandate** | Process Regulation | A process regulation that is the output of an act of directive communication performed in a meeting | The thing the chair issues. CQ1–CQ7 all turn on it |
| **Decision Meeting** | ≡ (defined) | An act of meeting with a part that is a directive act, by a person bearing an authority role, whose output is a mandate | CQ4. Never asserted; the reasoner infers it |
| **Mandate Identifier** | Non-Name Identifier | Designates a mandate, e.g. "M06 v1.1" | Identity across documents (CQ1, CQ3) |
| **Meeting Minutes** | Report | A report that gives an account of a meeting, including any mandates issued in it | CQ3 |
| **Official Letter** | Document Content Entity | Addressed in an official capacity; may restate a mandate by identifier | CQ3: the second source for M06 v1.1 |
| **Meeting Presentation** | Document Content Entity | Prepared to be shown to a meeting's participants | Carries the objectives (CQ5) |
| **Source Excerpt** (v1.0) | Information Content Entity | A located, verbatim part of a document that is about a mandate | CQ6, CQ7: evidence to the line |
| **Mandate Status Report** (v1.0) | Descriptive Information Content Entity | About a mandate; states, as of a date, its status and the due date then in force | CQ7: slippage without overwriting history |

Every class has an English `skos:definition` and an Arabic `skos:prefLabel`. The ROBOT report checks both with custom rules.

## 4.3 Relations

**Reused from BFO and CCO** (16 object properties): `has occurrent part`, `occurrent part of`, `has continuant part`, `continuant part of`, `has member part`, `has participant`, `precedes`, `realizes`, `bearer of`, `is carrier of`, `has agent`, `has output`, `is output of`, `prescribes`, `designates`, `is about`.

**New** (only where nothing in CCO fits):

| Property | Kind | Domain → range | Why not reuse |
|---|---|---|---|
| `evidencedBy` | object | any statement → Source Excerpt | CCO has no "derived from source" relation. Aligned to `prov:wasDerivedFrom` with `skos:closeMatch` |
| `hasStatus` | object | Status Report → SKOS concept | Status values are a vocabulary, not classes (see D9) |
| `asOf` | data, functional | Status Report → `xsd:dateTime` | The date from which the report counts. Not a BFO temporal region, because no CQ reasons over intervals |
| `dueDate` | data, functional | Status Report → `xsd:dateTime` | The deadline the report states |
| `locator` | data, functional | Source Excerpt → string | Where in the document: item, section, row |
| `exactWords` | data, functional | Source Excerpt → string | The verbatim text. Replaces CCO's deprecated `has text value` (see D10) |

## 4.4 Axioms

```
DecisionMeeting ≡ ActOfMeeting ⊓ ∃hasOccurrentPart.(ActOfDirectiveCommunication
                    ⊓ ∃hasAgent.(Person ⊓ ∃bearerOf.AuthorityRole)
                    ⊓ ∃hasOutput.Mandate)

Mandate ⊑ ProcessRegulation ⊓ ∃isOutputOf.(ActOfDirectiveCommunication ⊓ ∃occurrentPartOf.ActOfMeeting)

MandateIdentifier ⊑ NonNameIdentifier ⊓ ∃designates.Mandate

SourceExcerpt ⊑ InformationContentEntity ⊓ ∃continuantPartOf.DocumentContentEntity ⊓ ∃isAbout.Mandate

MandateStatusReport ⊑ DescriptiveInformationContentEntity ⊓ ∃isAbout.Mandate
```

**Inherited axioms the tests rely on.** These come from BFO and CCO, not from me, and they do most of the error-catching:

| Inherited axiom | What it catches here |
|---|---|
| Continuant ⊓ Occurrent ⊑ ⊥ (BFO) | D07: a mandate typed as the work it requires (a Planned Act) |
| Independent continuant ⊓ Generically dependent continuant ⊑ ⊥ (BFO) | Test 4a: a mandate typed as a person. Also D10: `has text value` turning an excerpt into a file |
| Descriptive ICE ⊓ Prescriptive ICE ⊑ ⊥ (CCO) | Test 4c: a status report typed as a mandate. *Saying* where a directive stands is not *issuing* one |

## 4.5 Key modelling decisions

Each decision names the alternative I rejected. The decisions marked v1.0 are new in the final project.

**D1. A mandate is a Process Regulation, not a Planned Act, an Objective or an IAO directive information entity.**
CCO defines Process Regulation as prescribing a process as required, and as "the output of" a process that realizes an authority role. That is exactly a chair's directive. *Planned Act* is the work, not the directive. D07 shows what goes wrong when the two are merged, and the reasoner rejects it. *Objective* is a goal, which a mandate serves but isn't. IAO's *directive information entity* fits in spirit but has no authority condition, so it is aligned with `skos:closeMatch`, not used as the parent.

**D2. Each version of a mandate is a separate mandate. Recurrence is an ordering between acts, not a version attribute.**
M06 v1.1 is not M06 v1.0 edited. It is a new directive, output by a later act of deciding, and the earlier act `precedes` it. The alternative, one mandate with a changing version number, would overwrite history and make CQ1 (recurrence) unanswerable from the graph. Smith's *Document Acts* supports this: each act of directing is a new act with its own effects.

**D3. Decision Meeting is defined, never asserted.**
Nobody types a meeting as a decision meeting. HermiT infers it from what happened in the meeting. This turns the v2 written definition into a machine test. It also gives a negative case: the status briefing (meeting 3) must stay unclassified, and it does.

**D4. Authority is a role the chair bears and the deciding act realizes.**
This encodes Smith's felicity condition: a directive only succeeds if the speaker has the authority to issue it. Failure test 4b checks that a directive by someone with no authority role does *not* make a decision meeting. The alternative, modelling the chair's position as a class of person, would make authority permanent rather than something realized in a particular act.

**D5. Documents are information; files are carriers. "Minutes contain mandates" is asserted per document, not as an axiom.**
Minutes are a Report, a generically dependent continuant. The file is an Information Bearing Entity. The minutes of meeting 3 contain no mandate, so `MeetingMinutes ⊑ ∃hasContinuantPart.Mandate` would be false.

**D6. IAO is aligned by SKOS mappings, not imported.**
CCO is the course's and the intelligence domain's mid-level ontology, and it has the deontic terms the pattern needs. IAO-Intel shows the intelligence-document typology under IAO, so the mappings (`skos:exactMatch` IAO *report*, `skos:closeMatch` IAO *directive information entity*, etc.) let a reader cross over without mixing two hierarchies in the reasoner. SKOS mapping properties are declared as annotations so that they never reach HermiT.

**D7. Only the needed slice of CCO is imported (BOT extraction).**
`robot extract --method BOT` takes each term in `cco-terms.txt` and everything above it up to BFO, with the axioms needed to keep their entailments, including the disjointness axioms in the table above. The full CCO merge would slow the reasoner and add thousands of unused terms. The module is regenerated, never edited by hand.

**D8 (v1.0). A source excerpt is a separate entity from the mandate it is about.**
The obvious alternative is to attach a page number and a quote to the mandate itself. That fails as soon as the same mandate is stated twice. M06 v1.1 is stated in the English minutes, restated in an **Arabic** letter and reported in a tracker row: one mandate, three excerpts, in different words and languages. So the excerpt is its own information content entity. It is a part of one document and `is about` the mandate (CCO's aboutness relation; Smith and Ceusters 2015 give the account of aboutness that IAO and CCO adopt). Corroboration then becomes countable: several excerpts from different documents about one mandate.

**D9 (v1.0). Status is a dated report that is never overwritten, and status values are a SKOS vocabulary, not classes.**
A status report is a Descriptive ICE about a mandate, with `asOf`, `dueDate` and an optional `hasStatus`. Each new report is a new individual. The alternative, a status property on the mandate that gets updated, would destroy the evidence CQ7 needs: you can't see that a due date moved if the old one has been replaced.
*Open* and *completed* are SKOS concepts because they classify reports and carry no axioms of their own. Making them OWL classes would add hierarchy with nothing to reason about.
**A missing fact stays missing.** The meeting 4 minutes set due dates but give no status, so those reports have no `hasStatus`. CQ7 reports "not stated" rather than assuming "open".

**D10 (v1.0). `exactWords`, not CCO's `has text value`. The reasoner forced this decision.**
My first build reused `cco:has text value` for the quote, and HermiT reported the ontology inconsistent. The property's domain is Information Bearing Entity, the physical carrier. Using it on an excerpt therefore inferred that the excerpt was a material thing, and BFO makes that disjoint with information content. CCO 2.2 also marks the property deprecated and asks modellers to use a more specific one. `:exactWords` is that property, with domain Source Excerpt. This is a real example of reuse checked by reasoning rather than by label: the name fit, the axioms did not.

**D11 (v1.0). Dates are `xsd:dateTime`, not `xsd:date`.**
`xsd:date` is not in the OWL 2 datatype map. HermiT and ROBOT's `explain` refuse literals of that type. A day is written as midnight (`2026-02-24T00:00:00`), and the property ranges can then be stated in OWL.

**D12 (v1.0). OWL says what is true by definition; SHACL says what our data must contain.**
OWL is open-world: a mandate with no recorded source is not a contradiction, because the source may simply be unknown. But an intelligence answer with no source can't be defended. So the two are split:

| Rule | Where | Why |
|---|---|---|
| Every source excerpt is part of some document | OWL | True by definition of *excerpt* |
| Nothing is both a status report and a mandate | OWL (inherited) | True by definition, and a contradiction if broken |
| Every mandate we hold has at least one excerpt we can show | **SHACL** | Not true of every mandate in the world, but required of every mandate in our graph |
| Every status report has exactly one as-of date and points to its excerpt | **SHACL** | A data-completeness rule |

The SHACL failure test (`tests/unsourced-mandate.ttl`) shows the difference: HermiT finds it consistent, and SHACL reports four violations. The same split is used in the MVP method (see `08-method-and-practice.md`).

**D13. The BFO/CCO route, compared with a W3C-vocabulary route.**
The same pattern can be built on lighter web vocabularies. I built and tested that alternative for my MVP worked example (`08-method-and-practice.md`): Mandate ⊑ `prov:Entity`, Meeting ⊑ `prov:Activity`, departments as `org:OrganizationalUnit`, posts as `org:Post`.

| | BFO/CCO route (this ontology) | W3C route (PROV-O, ORG, Dublin Core) |
|---|---|---|
| Category errors (mandate as task, as person, as report) | **Caught by inherited disjointness**: D07, 4a, 4c, D10 | Not caught unless you import PROV-O's axioms or add your own disjointness |
| Authority and felicity conditions | Authority Role, `realizes` | No native term; ORG `Post` comes closest |
| A post nobody currently holds | Harder: a CCO role needs a bearer | Easy: `org:Post` exists without a holder |
| Learning curve for a non-ontologist team | Steeper | Gentler |
| Interoperability | With other BFO/CCO intelligence ontologies (IAO-Intel, the CCO cyber work) | With general web and open-data tools |

For an intelligence use case, where a category error can turn a report into a directive, the error-catching is worth the cost. The two routes are bridged where useful: `evidencedBy skos:closeMatch prov:wasDerivedFrom`.

**D14. One named graph per document.**
Nothing is merged in a way that loses its source (Sikos 2023: a knowledge graph as named graphs, one per source). This is what makes the document-level provenance questions (X01, X02, X04) answerable, and it complements CQ6, which works at the line level.

## 4.6 A small example: the trail behind one answer

CQ7 flags M06 v1.1. Here is everything the graph holds that leads to that row (abridged from `ontology/test-individuals.ttl`):

```turtle
:deciding_m06_v1_0 obo:BFO_0000063 :deciding_m06_v1_1 .        # re-issued (CQ1)
:deciding_m06_v1_1 cco:ont00001833 :chair_1 ;                    # has agent
                   obo:BFO_0000055 :authority_role_1 ;           # realizes (CQ2)
                   cco:ont00001986 :m06_v1_1 .                   # has output

:minutes_4 obo:BFO_0000178 :ex_m06_v1_1 , :sr_m06_v1_1_a .       # has continuant part
:ex_m06_v1_1 a :SourceExcerpt ; :locator "Item 3" ;
    :exactWords "The Chair directed the operations lead to close the gaps in the operating model and resubmit it (M06 v1.1) by 31 March 2026."@en ;
    cco:ont00001808 :m06_v1_1 .                                  # is about
:sr_m06_v1_1_a a :MandateStatusReport ; cco:ont00001808 :m06_v1_1 ;
    :asOf "2026-02-24T00:00:00"^^xsd:dateTime ; :dueDate "2026-03-31T00:00:00"^^xsd:dateTime ;
    :evidencedBy :ex_m06_v1_1 .                                  # no status: the minutes give none

:letter_1 obo:BFO_0000178 :ex_m06_v1_1_letter .
:ex_m06_v1_1_letter a :SourceExcerpt ; :locator "Paragraph 2" ;
    :exactWords "نذكّر بالتكليف رقم M06 v1.1: سدّ فجوات نموذج التشغيل وإعادة تقديمه في موعد أقصاه 31 مارس 2026."@ar ;
    cco:ont00001808 :m06_v1_1 .                                  # same mandate, another language

:sr_m06_v1_1_b a :MandateStatusReport ; cco:ont00001808 :m06_v1_1 ;
    :asOf "2026-04-02T00:00:00"^^xsd:dateTime ; :dueDate "2026-04-30T00:00:00"^^xsd:dateTime ;
    :hasStatus :status_open ; :evidencedBy :ex_tr_m06 .         # the tracker row
```

The answer "M06 v1.1: due date moved, 31 March → 30 April, still open as of 2 April" is not stored anywhere. It is derived from two reports that are both kept, and each of them points to the line it came from.

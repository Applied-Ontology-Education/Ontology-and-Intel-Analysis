# Maritime Sanctions Evasion Detection Ontology

**Final Project — Intelligence Analysis**

---

## 1. Ontology Artifact

The ontology imports the full Common Core Ontologies (CCO) merged release and BFO
(via CCO), and adds exactly one new class,
`Act of Ship to Ship Transfer`, as a subclass of CCO's `Act of Cargo
Transportation` (`ont00000595`). All other instances, (vessels, identifiers,
identity change events, flags, AIS gaps, timestamps) are modeled using
existing CCO/BFO vocabulary with no other new classes or object properties
introduced. 

---

## 2. Intelligence-Analysis Problem Statement

Sanctions are economic restrictions used to target illicit trade, shadow
fleets, and state sponsored extortion. In the United States, the Office of
Foreign Assets Control (OFAC)
maintains the Specially Designated Nationals and Blocked Persons List (SDN
List). This is a database of individuals, groups, companies, and vessels whose
assets are blocked and U.S. persons are generally prohibited from
doing business with. Other jurisdictions maintain their own, separate lists, and
designation is not consistent across them: a vessel blacklisted by the
U.S. may not appear on the European Union's list at all. Since being on the list itself is jurisdiction dependent, a better analysis of suspicious activity depends on behavior: identity change, AIS gaps, and
ship-to-ship (STS) transfers used to evade surveillance, regardless of
which list is doing the watching.

No single one of these behaviors is inherently suspicious. AIS gaps occur
for seemingly normal reasons (equipment failure, piracy risk-zone transits,
congested traffic lanes); flags, names, and ownership change for ordinary
commercial reasons; and STS transfers are routine in commercial shipping,
most commonly for refueling. The analytic problem is not
detecting any one of these behaviors, but it is detecting when they
*co-occur in a specific temporal sequence* that is a clearer indicator of
evasion.

---

## 3. Scope Statement

Detecting those patterns is exactly what this ontology is built to do: it
represents vessel identity, flag changes, AIS gaps, and ship-to-ship
transfers as interrelated events, connected by the temporal relationships
between them, so that a specific sequence can be queried directly rather
than pieced together by hand.

**This ontology represents:**

- Vessels and their identifiers (MMSI, IMO number, name), linked via
  CCO's `designates`/`designated by` relation pair
- Identity change, flag change, AIS gaps, and ship-to-ship transfers as
  discrete, timestamped events
- The temporal relationships between these events (precedence, overlap,
  duration-threshold comparisons) needed to answer the five competency
  questions below

**This ontology deliberately does not represent:**

- **Sanctions-list membership or jurisdiction.** As discussed above, no
  specific list (OFAC SDN, EU, or otherwise) is modeled, and no attempt is
  made to reconcile their inconsistencies.
- **Beneficial or corporate ownership.** CQ3, as originally worded,
  referenced a change of "owner." Ownership was
  scoped out of this project: modeling corporate ownership structures,
  shell companies, and ownership chains is a substantially different and
  more complex problem than the identity/flag/AIS-gap detection modeled
  here, and was judged out of scope given the project's size. CQ3's
  wording was revised accordingly to cover flag and identifier change only.
- **Cargo contents or legal determinations.** The ontology surfaces
  behavioral patterns consistent with evasion; it does not assert that a
  detected pattern constitutes an actual sanctions violation, and it does
  not model what cargo was transferred.


---

## 4. Competency Questions and Intended Analytic Uses

Each competency question corresponds to a tested SPARQL query
(`queries/cqN_sparql.rq`) run against the scenario data
(`scenarios/maritime-sanctions-evasion-scenario.ttl`). Results for all five
are saved in `results/cq_test_results.txt`.

| # | Competency Question | Analytic purpose |
|---|---|---|
| CQ1 | Which vessel participated in a ship-to-ship transfer? | Identifies all STS activity, a starting point for further filtering. |
| CQ2 | Which vessels had an AIS transmission gap longer than a specified duration? | Flags vessels with unusually long "dark" periods. |
| CQ3 | Which vessels experienced an AIS gap within a specified period after changing their flag and/or name? | Flags the "re-flagging before going dark" pattern often used to disconnect a vessel from its current history. |
| CQ4 | Which vessels participated in a ship-to-ship transfer during, or within a specific period of, an AIS gap? | Flags the classic "transfer during the blackout" pattern. |
| CQ5 | Which vessels exhibit a specified sequence of identity change, AIS gap, AND ship-to-ship transfer within a defined window? | Does a vessel show the *full chain* (identity change → gap → transfer) in a tight enough window to be a strong indicator of deliberate evasion? |

The scenario was syntheically created with five vessels:

- **Vessel1** — the full suspicious chain: MMSI/name change, flag change,
  an 84-hour AIS gap starting shortly after, and an STS transfer during
  that gap
- **Vessel2** — a clean STS counterparty to Vessel1's transfer, with none
  of the other suspicious traits
- **Vessel3 / Vessel4** — a clean pair performing a routine STS transfer
  with no identity change and no AIS gap
- **Vessel5** — an AIS gap with no identity change and no STS transfer


---

## 5. Modeling Documentation

### Key Classes

- **`Act of Ship to Ship Transfer`** (new class): subclass
  of CCO's `Act of Cargo Transportation` (`ont00000595`). Represents a
  Payload moved from one Watercraft to another at sea. Deliberately kept
  as a thin subclass rather than a heavily axiomatized class: the
  competency questions need to identify *that* a transfer occurred and
  *when*, not characterize cargo type or legality, which is out of scope.
- **`Watercraft`** (`ont00000440`, reused): CCO's existing class for
  vessels, inherited through `Vehicle` → `Material Artifact` →
  `Object` → `Material Entity` → `Independent Continuant` → `Continuant` →
  `Entity`.
- **`Stasis`, `Loss of Generically Dependent Continuant`, `Gain of
  Generically Dependent Continuant`** (`ont00000335`, `ont00000542`,
  `ont00000013`, reused): CCO's standard pattern for representing a
  change in which GDC (here, an MMSI) a bearer carries over time. Used to
  model a vessel's identity change as a discrete event rather than an
  instantaneous property update.


### Key Relations

- `participates_in` (`bfo:0000056`): links a continuant (a vessel, an
  identifier, a physical flag) to a process it takes part in (an identity
  change, an AIS-employment period, an STS transfer)
- `is_carrier_of` (`bfo:0000101`): links a bearer to a generically
  dependent continuant it carries (e.g., a physical flag object to its
  Designative ICE)
- `location_of` (`bfo:0000124`): links a vessel to the physical flag
  object it carries
- `designates` / `designated_by` (`ont00001916` / `ont00001879`): links a
  Designative Information Content Entity (an identifier) to the entity it
  denotes (a government, for a flag designation; a vessel, for its
  name/MMSI/IMO number)
- `precedes` (`bfo:0000063`), with `disrupts` (`ont00001888`) and
  `process_starts` (`ont00001933`) used in places for a more specific
  ordering: sequences the Stasis/Loss/Gain-of-GDC events that make up an
  identity change

### Design Diagrams

Before writing any Turtle, I built a set of Mermaid diagrams (`diagrams/`)
laying out the classes, instances, and relations for each pattern this
ontology models: MMSI change, name change, flag change, AIS gap, and
their combination with a ship-to-ship transfer. These diagrams fixed the
relation choices used throughout the ontology. The scenario file
(`scenarios/maritime-sanctions-evasion-scenario.ttl`) implements these
diagrams directly. 

---

## 6. Sources and Reused Content

**Ontologies reused:**
- Common Core Ontologies (CCO), merged release
  `https://raw.githubusercontent.com/CommonCoreOntology/CommonCoreOntologies/refs/heads/develop/src/cco-merged/CommonCoreOntologiesMerged.ttl`: the great majority of all classes, relations,
  and modeling patterns in this ontology are reused directly from CCO, with
  only one new class added.
- Basic Formal Ontology (BFO), imported transitively through CCO,  supplies
  the top-level continuant/occurrent distinctions and core relations
  used throughout.

**Scholarly / standards sources:**
**Scholarly / standards sources:**
- U.S. Department of State, U.S. Department of the Treasury, and U.S.
  Coast Guard (2020). *Sanctions Advisory for the Maritime Industry,
  Energy and Metal Sectors, and Related Communities.*
- Chairman of the Joint Chiefs of Staff (2013). *Joint Publication 2-0:
  Joint Intelligence.* U.S. Department of Defense.
- Morosoff, P., Rudnicki, R., Bryant, J., Farrell, R., & Smith, B. (2015).
  *Joint Doctrine Ontology: A Benchmark for Military Information Systems
  Interoperability.* Semantic Technology for Intelligence, Defense, and
  Security (STIDS), CEUR Workshop Proceedings, Vol. 1325, pp. 2–9.

---

## 7. Analytic Value and Limitations

**Analytic value.** This ontology demonstrates that a small set of
publicly documented sanctions evasion indicators can be formally modeled
and queried, rather than monitored as independent flags. In
an operational context, an analyst (or an automated triage system) could
use the same query pattern as CQ5 to generate ranked alerts from a live
AIS and vessel registry feed, prioritizing vessels that show the full
temporal sequence over those exhibiting only one trait. This works to reduce
the false positive volume that a single indicator approach would produce.

**Limitations:**
- **Ownership is out of scope** (Section 3). A vessel that evades purely through
  ownership structure changes, with no flag/name change, would not be
  flagged by this ontology.
- **Hypothetical, synthetic test data.** The scenario was built to prove
  the ontology's discriminating power under controlled conditions, not
  validated against real world data.
- **Hard thresholds.** The "within 72hours" / "longer than 48 hours" thresholds    
  used in CQ2/CQ3 are fixed parameters in each query, so a vessel one hour outside a threshold is treated identically to one far outside it.


**What a more mature or operational system would need:**
- A real data ingestion pipeline mapping live AIS messages and vessel
  registry records into this ontology's individuals
- Explicit ownership/beneficial-ownership modeling, to satisfy CQ3's full
  original scope


---

## Evaluation and Validation

This ontology was evaluated using several of the methods to test the specific claims made:

**1. Consistency checking (ROBOT + HermiT).** The ontology (classes +
scenario data) was run through ROBOT's `reason` command with the HermiT
reasoner after every substantive change. The final run completed with
exit code 0 and no inconsistency reported
(`results/reasoning_log.txt`).

**2. Reasoner caught modeling errors, fixed.** Three genuine logical
contradictions were caught by HermiT during development, not by manual
review:
   - `bearer_of` (has SDC range) used for a GDC identifier → fixed with
     `is_carrier_of`
   - `has_participant` (has Occurrent domain) used in the wrong direction on a
     vessel → fixed with `participates_in`
   - `has_date_value` (has Information Bearing Entity domain) asserted
     directly on a Measurement ICE (a GDC) → fixed by introducing the
     Record pattern

**3. Competency question evaluation against engineered test cases.** Five
vessels were specifically constructed (Section 4) so that each competency
question has both vessels that *should* match and vessels that share only
one superficial trait and *should not* match. All five SPARQL queries
were run against the scenario (`results/cq_test_results.txt`) and
produced exactly the expected results: CQ1 matched all 4
STS involved vessels; CQ2 matched the 2 vessels with long gaps; CQ3, CQ4,
and CQ5 each matched only Vessel1, the only vessel involved in the
full suspicious pattern. CQ3 and CQ5 additionally each returned two
distinct result rows for Vessel1: one for the identifier change,
one for the flag change. 

**4. Inferred classification inspection.** Materializing inferred class
assertions (`robot reason --axiom-generators "ClassAssertion"`) over a
named individual (Vessel1) showed no additional inferred type beyond its
asserted `Watercraft` type. This was confirmed to be the expected
behavior of ROBOT's direct type materialization (it reports only the most
specific type per individual) rather than evidence of a problem, and the
full asserted superclass chain (Watercraft → Vehicle → Material Artifact →
... → Entity) was instead confirmed by direct inspection of the CCO
source file's `rdfs:subClassOf` chain.

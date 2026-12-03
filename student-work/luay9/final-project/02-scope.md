# 2. Scope statement

**Scope rule:** a class or relation is in the ontology only if a competency question needs it (see [`03-competency-questions.md`](03-competency-questions.md)). Everything else is left out on purpose, and listed below with the reason.

## What the ontology represents

| Area | Entities |
|---|---|
| Meetings and what happens in them | Act of Meeting; acts of directive communication (deciding) and other acts of communication (briefing); acts of official documentation (minuting); the order between them (`precedes`) |
| Who acts, and on what authority | Persons, the group of attendees, the authority role a chair bears and realizes when deciding |
| Directives | Mandates (as CCO Process Regulations), each version a distinct mandate; mandate identifiers; the planned act a mandate prescribes; the objective that also prescribes it |
| Documents | Minutes, presentations, official letters and tracker notes (reports) as information content; the files that carry them as information bearing entities |
| **Evidence (v1.0)** | Source excerpts: a located, verbatim part of a document that is about a mandate |
| **Status over time (v1.0)** | Dated mandate status reports: as-of date, due date, status value from a small SKOS scheme, and the excerpt each was read from |
| Provenance by document | One named graph per document (`results/extendability/program-a.trig`) |

## What it deliberately does not represent

| Left out | Why |
|---|---|
| Meeting dates as BFO temporal regions | No CQ needs to reason over time intervals. Dates the CQs do need (as-of and due dates) are data values on status reports. Meeting dates stay as comments. |
| The truth of a report | A status report records **what a document says**, not what happened. "Completed" means "the tracker says completed". Checking that against the world is analysis the ontology supports but doesn't do. |
| Source reliability and analyst confidence | No grading scale (such as Admiralty codes) is modelled. Corroboration is counted (X04, CQ6), but no weight is given to sources. See [`06-value-and-limitations.md`](06-value-and-limitations.md). |
| Topics discussed in a meeting | In the v2 pattern, but no CQ needs it |
| Online vs. in-person meetings | CCO's Act of Meeting covers both, and no CQ distinguishes them |
| Persons' identities beyond a label | Synthetic data, no CQ about people other than CQ2 |
| Hypotheses, competing explanations, structured analytic techniques | Out of scope: the ontology supplies sourced facts and indicators to such techniques; it doesn't model them |
| The priority file (dossier) above the programme | Belongs to the file-engineering layer above this pattern |
| Partial completion, progress percentages, KPIs | *KPI* was met in D03 and parked as a SKOS concept, because no CQ needs it yet |
| Free-text extraction | Documents are read into the graph by hand. Automated or LLM extraction is future work, and would be checked by the same reasoner, SHACL and regression loop |

## Boundaries of the evidence

- One synthetic programme, eight documents. The results show the mechanism works, not that it scales.
- The answers are only as complete as the documents read in. CQ7 says "past due **as of the latest report we hold**".

# 1. Intelligence-analysis problem statement

## The analytic problem

An executive who chairs a programme committee is an intelligence consumer. They set the priorities, and they need to know whether the directives they issue are being carried out. Collection is already happening: every meeting produces minutes, every review produces a deck, and follow-ups produce letters and tracker notes. **No analytic layer sits between the collection and the consumer.** The answers are spread across many documents, in more than one language, and each document is read once and filed.

So the questions the chair's office actually asks are slow and error-prone to answer:

- Which directives have I had to issue more than once? A directive that keeps coming back is an **indicator** that execution is failing.
- Which directives are past due, or have had their due date quietly moved?
- On what authority was each directive issued?
- What exactly does each document say about a directive, and where? **Is the claim corroborated, or does it rest on one source?**
- When two documents disagree, which one is wrong?

These are the classic stages of the intelligence cycle on a small scale: a requirement (the chair's questions), collection (committee records), processing (reading them into one structure), analysis (recurrence, slippage, corroboration) and dissemination (an answer the chair can trust because it cites its source).

## Why this is intelligence analysis

Miller (2022) treats intelligence as knowledge gathered and analysed to serve a decision-maker's purposes, usually under conditions where some of that knowledge is hard to get. Here the decision-maker is an executive, not a commander, but the structure is the same. The domain is strategic and organisational intelligence: what an organisation's own records say about whether its decisions are being acted on.

Mandrick and Smith (2022) describe the core difficulty: information trapped in heterogeneous silos can't be integrated by meaning-blind statistical methods alone. Committee files are a small, concrete case of that. The same directive appears as "M06 v1.1" in the minutes, as "التكليف رقم M06 v1.1" in a letter, and as a row in a tracker. A keyword search treats these as three things, and a language model may merge them with something else.

## Why ontology helps

| Need | What the ontology gives it |
|---|---|
| Recognise the same directive across documents and languages | A mandate is one entity with an identifier that works like a tracking number (Smith, *Document Acts*). Each document has it as a part; none of them *is* it. |
| Separate the directive from the paper it's on and the work it requires | BFO and CCO keep information content, physical carriers and processes apart. A document that confuses a directive with its task is rejected by the reasoner (D07). |
| Classify meetings by what happened in them, not by what someone typed | *Decision meeting* is a defined class. HermiT infers it from the acts that took place; nobody asserts it. |
| Defend every answer | v1.0 links every statement to a **source excerpt**: the document, the locator and the exact words (CQ6). |
| Keep history instead of overwriting it | Status and due dates are **dated reports**. A later report never replaces an earlier one, so a moved due date is visible (CQ7). |
| Grow one document at a time without redesign | One named graph per document. Each new document is reasoned, checked and regression-tested before it is accepted (sustained extendability). |
| Ground AI-supported analysis | The graph is the reviewed, sourced structure a language model can be given in place of the raw files. My PHI 637 paper (*Trapped Knowledge*, 2026) argues the human-built structure is what the model can't generate for itself. |

## The test case

All data is synthetic: **Program A**, a fictional programme with four meetings, seven mandates, a deck, a follow-up letter, a tracker note and a deliberately bad status note. No real organisation, person or document appears. The pattern was first developed against real internal files, which are not published, in line with the course's sensitive-information policy.

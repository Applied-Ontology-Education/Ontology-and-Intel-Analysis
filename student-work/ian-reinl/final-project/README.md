# Fraud Verification Ontology (FVO)

**PHI 579 Final Project · Ian Reinl · Fall 2026**

## 1. Ontology Artifacts

This folder contains the final project for PHI 579 - Ontology and Intelligence Analysis Fall 2026. It includes .ttl files for the Fraud Verification Ontology (FVO), SPARQL queries for relevant competency questions, and this .md file:

- fvo.ttl
- fvo-scenarios.ttl
- imports/
- queries/

## 2. Intelligence-Analysis Problem Statement

When a bank's machine learning model flags a purchase as potentially fraudulent, the bank calls or texts the contact number on file for the account and asks whether the cardholder made the purchase. This process gets recorded as something like "customer confirmed," and the alert is closed. Additional information later recorded about the customer, the purchase, or the confirmation process is often siloed. If an initial analysis is challenged, the evidence needed to make an assessment is scattered and saved in a way that is not easily queryable. Furthermore, current models of the customer confirmation process collapses several distinctions that are needed to make the information that is produced meaningful and searchable. 

This is an intelligence analysis problem in Miller's (2022) sense in that the fraud team is engaged in joint epistemic action, and the goal is knowledge as justified true belief about who did what. 

## 3. Scope Statement

In scope for this project is the card, account, card use, verification process, analysis process, and the roles realized in these acts. Specific hypothetical scenarios were chosen to ground modeling decisions, including no fraud, as a baseline situation, third-party or account takeover fraud, and first-party fraud.

Out of scope is the bank's machine learning model and why a purchase gets flagged as suspicious in the first place. Also, the account opening and card issuing processes are deliberately left out.

## 4. Competency Questions

Questions that drove the modeling decisions made in the building of this ontology include:

- **What did each respondent state when contacted, and how confidently did the analyst affirm it?** This separates source reporting from the analyst's assessment of it. In intelligence work, a source's report and an analyst's judgment about it are different things.
- **Which determinations relied on a reply from a contact number that was put on file for that same account within 14 days before the verification attempt?** This tests an indicator of account takeover.
- **Which propositions were affirmed in opposite directions by different determinations, by whom, and when?** This shows where an early analysis judgement was made in a case, where it was overturned, and tracks provenence of decisions about the same propositions. Intelligence judgments need to be accountable, and a later analyst should be able to see what was believed, by whom and when.
-  **Which determinations affirmed an identity proposition that no authentication checked?** Finds identity authentications that no authentication checked.
- **Which card uses were made by someone who does not bear the cardholder role on the account?** This query uses the ground truth data to show how the third-party fraud scenario could be queried.
- **For each identity proposition, was it true, and what did each analyst record about it?** Evaluates analytic accuracy against ground truth. Intelligence organizations improve by checking past judgments against what turned out to be true, using ground truth to assess intelligence analysis models. 
- **Which contact numbers were on file for the account when each verification attempt was made, and which one did the attempt use?** This looks at provenance at a point in time.
- **Which purchase did the bank ask about, and did the reply address that purchase?** Checks that the response actually answers the question, and keeps unanswered attempts visible.
- **Which identity propositions did the respondent state, and which did an analyst infer?** The distinction between what a source said and what an analyst concluded from it.

## 5. Modeling documentation

**Classes**
- **Cardholder role** as a d-acts deontic role: the entitlement to use cards issued on the account 
    - *versus* **card user role** as a BFO role: borne by whoever has access to the card or its number and realized only in card use acts. I split these following Smith, Loddo and Lorini (2020), because a card is a credential that lets you exercise a right without granting it, so fraud becomes a mismatch between the two roles instead of a "fraudster" type.
- **Response act** as a CCO Act of Representative Communication: has a person as agent and sentence content as output. I modeled the reply as an act separate from what it says so that the person who replied and the content of the reply can be recorded and questioned independently.
- **Dispute report** as a CCO Act of Representative Communication: has a purchase denial as output. I gave disputes their own class because a dispute is a later, separate report from a possibly different person, and analysts need to weigh it against the original reply rather than overwrite it.
- **Purchase confirmation** and **purchase denial** as ArgO statements: each is about a card use. I made these ArgO statements so they can be accepted and affirmed like any other proposition, and so a confirmation and a later denial about the same purchase can be compared directly.
- **Identity proposition** as an ArgO statement: is about a person and about an act of communication. I separated identity from the reply so that "the respondent was Susan" can be either something the respondent said or something an analyst inferred, without putting words in the respondent's mouth.
- **Contact detail change act** as a CCO Act: has the account record as participant, the replaced number as input and the new number as output. I tied the change to the account record so that a recent change on one account wouldn't flag a verification on another account that shares the same number.
- **Analyst acceptance** as a defined class, equivalent to an ArgO act of accepting that realizes an analyst role: has a person as agent and sentence content as input. I made this a defined class so the reasoner classifies an analyst's "customer confirmed" as an acceptance without my asserting it, and I used ArgO's accepting/affirming distinction because a reported statement is first taken up as a working hypothesis, not believed.
- **Verification determination** as an ArgO act of affirming: has a person as agent, sentence content as input, and a confidence measurement as output. I kept the determination disjoint from the acceptance (through ArgO) so an analyst's working hypothesis and their actual belief are never recorded as the same act, and only the determination produces a confidence.
- **Confidence measurement** as a CCO Ordinal Measurement Information Content Entity: is an ordinal measurement of a sentence content, ranked −2, −1, 1 or 2. I used an ordinal scale with no zero as a placeholder for the ranking system fraud analysts might use.
- **Verification prompt** as a CCO Information Content Entity: is the output of a verification attempt and is about the card use being asked about. I added the prompt so that a verification attempt is linked to its purchase even when no one replies.
- **Account record** as a CCO Descriptive Information Content Entity: is about a cardholder role and has the contact numbers on file as parts. 
- **A contact change belongs to an account.** In my first version, one of my CQs linked the change act to the verification attempt only through the phone number, so if two accounts shared a number and only one of them had added it recently, the query would flag both. The change act now has the account record as participant, and this query now finds the account through the prompt (attempt → prompt → card use → card number → account record) and requires the change act to be on that same account.
- **Roles** and **ICEs**: Following BFO, I represent people through the roles they bear (cardholder, card user, analyst) rather than as subclasses of Person. Following CCO and Smith and Ceusters (2015), I also keep information content entities distinct from what they are about, so a card number, an account record, and a statement are each separate from the card, the account holder, or the purchase they refer to.
- **Relations:** I didn't define any new object properties. Everything uses BFO 2020 or CCO relations

### Key axioms

```turtle
fvo:AnalystAcceptance owl:equivalentClass
    [ owl:intersectionOf ( argo:actofaccepting
        [ a owl:Restriction ; owl:onProperty obo:BFO_0000055 ;      # realizes
          owl:someValuesFrom fvo:AnalystRole ] ) ] .

fvo:CardUserRole rdfs:subClassOf
    [ a owl:Restriction ; owl:onProperty obo:BFO_0000054 ;          # has realization
      owl:allValuesFrom fvo:CardUseAct ] .

fvo:ContactDetailChangeAct rdfs:subClassOf
    [ a owl:Restriction ; owl:onProperty obo:BFO_0000057 ;          # has participant
      owl:someValuesFrom fvo:AccountRecord ] .

fvo:has_confidence_rank rdfs:range
    [ a rdfs:Datatype ; owl:oneOf ( -2 -1 1 2 ) ] .                 # simplified; typed as xsd:integer in the file
```    

## 6. Sources and reused content

### Reused ontology content
All entities extracted with original IRIs and definitions

- **BFO 2020** 
- **Common Core Ontologies**
- **ArgO** (Beverley et al. 2023) sentence content, statement, language act, act of accepting, act of affirming; the accepting/affirming disjointness. The language act definition comes from the paper, since the OWL file doesn't include one
- **Document Act Ontology (d-acts)** deontic role (IAO_0021008), credential role (IAO_0020024), authentication (IAO_0020023)

**Alignment axioms I added**
- `argo:languageact ⊑ cco:Act`
- `d-acts authentication ⊑ cco:Act`

**Adapted use:** d-acts defines the credential role as inhering in a concretization of an identity document. I follow the d-acts OWL axiom, which places the role in the bearer of the concretization, here the physical card.

### Literature and standards
- Beverley, J., Otte, J. N., Franda, F., Guillon, J.-B., Donohue, B., Ruttenberg, A., & Schreiber, Y. (2023). *ARGO: Arguments Ontology* [Preprint]. SSRN. https://ssrn.com/abstract=5381557
- Jensen, M., De Colle, G., Kindya, S., More, C., Cox, A. P., & Beverley, J. (2024). The Common Core Ontologies. In *Formal Ontology in Information Systems (FOIS 2024)*. arXiv:2404.17758.
- ISO/IEC 21838-2:2021. *Information technology — Top-level ontologies (TLO) — Part 2: Basic Formal Ontology (BFO).*
- Limbaugh, D., Kasmier, D., Ceusters, W., & Smith, B. (2020). Ontology and cognitive outcomes. *Journal of Knowledge Structures & Systems*, 1(1).
- Miller, S. (2022). National security intelligence activity: A philosophical analysis. *Intelligence and National Security*, 37(6), 791–808. https://doi.org/10.1080/02684527.2022.2076329
- Smith, B. (2014). Document acts. In A. Konzelmann-Ziv & H. B. Schmid (Eds.), *Institutions, Emotions, and Group Agents* (pp. 19–31). Springer.
- Smith, B., & Ceusters, W. (2015). Aboutness: Towards foundations for the Information Artifact Ontology. In *Proceedings of the 6th International Conference on Biomedical Ontology (ICBO 2015)*. CEUR Workshop Proceedings 1515.
- Smith, B., Loddo, O. G., & Lorini, G. (2020). On credentials. *Journal of Social Ontology*, 6(1), 47–67. https://doi.org/10.1515/jso-2019-0034

### Data

All scenario data is synthetic and was written by me. No real people, accounts, card numbers or phone numbers appear anywhere.

## 7. Analytic value and limitations

### Value

### Value

FVO keeps apart things a "customer confirmed" flag collapses, for example, who replied, what they said, what the analyst inferred, and how confident the analyst was. That lets an analyst reviewing a disputed case see every judgment in order, find identity judgments that were never authenticated (CQ4) or that relied on a recently changed phone number (CQ2), and see where earlier judgments were reversed (CQ3). Once cases are resolved, the same records show how accurate analysts' judgments were (CQ6).

### Limitations

Known limitations of this ontology include ground truth being included in the data, only two types of fraud are modeled, and the scenarios are small. These mean that there would need to be more effort to build the model for a larger scale. Contact numbers aren't time-indexed. Finally, data is not real banking data and is hypothetical. Known cases the ontology can't yet represent include joint accounts, a family member using a card with permission, and which number was on file at a given time as a represented fact rather than a derived one.

## Evaluation and Validation

I validated the ontology with the HermiT reasoner, which found the ontology and scenario data consistent with no unsatisfiable classes, and which inferred all four analyst acceptances from their definition without my asserting them. To check that the axioms rule out what they should, I ran negative tests. A confidence rank of 0 or 3, a timestamp without a time zone, an act typed as both acceptance and determination, and a card use typed as a card number all made the data inconsistent, while control cases (a rank of −1, a UTC timestamp) stayed consistent. I also used SPARQL checks to confirm that every card use, account record, and contact change has the links its class requires. All nine competency questions returned the results expected from the scenario design. To test John Beverley's shared-number case, I kept the original CQ2 as a regression test. Against a control scenario where two accounts share a phone number, it returns a false positive, and the revised CQ2 does not.

## Statement of AI Use

I used Claude (Anthropic), which helped me critique and revise the ontology and write the instance data, SPARQL queries, validation scripts, and drafts of parts of this document. I wrote parts of the ontology files, made the scope and modeling decisions, chose which suggested changes to adopt, rewrote the documentation, and ran and verified the reasoner and query results myself. I have reviewed and am responsible for all content.
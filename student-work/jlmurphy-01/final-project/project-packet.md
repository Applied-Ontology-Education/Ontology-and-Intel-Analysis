# Project Packet: Dynamic Targeting Domain Ontology

## 1. Intelligence-Analysis Problem Statement
Dynamic Targeting lacks a shared model of the process detailing the necessary inputs, outputs, decisions, and entities involved. This gap makes it difficult to track the progress and status of a target from first detection to the final assessment of the engagement.

---

## 2. Scope Statement
This domain ontology represents the Dynamic Targeting process’s six steps (**Find, Fix, Track, Target, Engage, and Assess**). It is designed as a process and product ontology that captures the status, decisions, and information about a target as it traverses the lifecycle, focusing on the necessary inputs and outputs for each process and phase. 

* **Out of Scope:** Specific weapon system classes and details regarding classified systems.

---

## 3. Competency Questions & Intended Analytic Uses

### Find Phase
* What evidence establishes hostile, neutral, or friendly allegiance, and does the entity present a potential military threat or mission relevance?

### Fix Phase
* What is the doctrinal standard for Positive Identification (PID) in this mission/ROE environment, what multi-source or correlated evidence supports it, and who holds PID approval authority (e.g., SIDO or designated authority)?
* How accurate is the target's location (e.g., horizontal/vertical error such as CE90/LE90, coordinate mensuration quality, and datum/reference frame), and is it sufficient for the intended weaponeering or sensor cueing?
* What is its dwell time versus its time-sensitive/dynamic vulnerability window, and how does that compare to kill-chain/engagement timelines?

### Track Phase
* Is the track current, accurate, and timely enough to support Target validation, weaponeering, and engagement decision-making?

### Target Phase
* Does engaging the target satisfy distinction, proportionality, military necessity, and applicable Rules of Engagement (ROE) / Special Instructions (SPINS)?
* Which munition, delivery profile, fuzing, and Desired Point of Impact (DPI/JDPI) achieve the required effect, and what is the Collateral Damage Estimate (CDE) relative to collateral damage thresholds and approval authority?
* Which friendly platform/weapon system is available and appropriately tasked, and who holds engagement/strike approval authority (e.g., CCO or delegated commander) under current conditions?

### Engage Phase
* Is a valid, current engagement order/clearance in place, and are all pre-release checks (location, track currency, ROE/CDE conditions, deconfliction) verified at the moment of execution?
* How was the engagement executed?
* What immediate reporting (such as inflight/execution reports) is captured, and what observations are passed immediately to Assess?

### Assess Phase
* Did the weapon/effect reach the intended aimpoint/target at the expected time, or did miss distance, fuzing, or target movement affect the outcome (Battle Hit Assessment / BHA)?
* What physical damage occurred to the target/aimpoint, and to what extent is the target's functional capability (mission performance) degraded, neutralized, or destroyed relative to the commander's desired effect (Battle Damage Assessment / BDA)?
* Is the desired effect achieved, or is a reattack, retasking, or shift to another phase/target required?

### General
* What is the target status of the entity at any given time, and how has it changed over the workflow?

---

## 4. Modeling Documentation

### Key Classes
* **Target, Dynamic Target, and Engaged Target Classes:** These defined classes are tied to specific necessary criteria that dictate when a material entity is designated as a `Dynamic Target` or an `Engaged Target`. Analysts often use these terms synonymously with the material entity itself. Extending the defined class `Target` allows for conceptual-based queries that feel more natural to the analyst, rather than requiring them to query a `Target Role` or manually reconstruct complex relational states.
* **Process Classes:** The ontology purposefully decomposes the dynamic targeting cycle into granular sub-processes that support their parent phases. Instead of treating each phase as an all-encompassing process, the sub-processes allow us to tie specific agents, authority roles, and information to each step—capturing target provenance, decision provenance, and temporal sequencing.

### Key Roles
* **Authority Roles:** Modeling authority roles establishes not only *who can* make a decision, but also records *who actually made* that decision. This provides critical audit trails for evaluating both successful and flawed target engagements. Furthermore, because roles like `Target Engagement Authority` are often delegated downward and inhere in multiple individuals, explicit role modeling clarifies authority distribution and enables automated compliance checks to verify that engagement agents held proper authorization.
* **Target Roles:** These roles serve as target designations to represent an entity's status as it moves across the F2T2EA process. Because a target is not always a target, these progressive roles capture contextual states based on incoming intelligence and command decisions. Crucially, this allows roles to be removed without distorting the underlying identity of the material entity (e.g., a tank can be a target at one moment and cease to be a target later depending on operational progression).

---

## 5. Sources and Reused Content
* Basic Formal Ontology (BFO)
* Common Core Ontologies (CCO)
* *An Overview of Common Core Ontologies* (2019)
* DoD Dictionary of Military and Associated Terms (2018)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3162.02A – *Methodology for Combat Assessment* (2021)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3505.01E – *Target Coordinate Mensuration Certification and Program Accreditation* (2024)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3370.01B – *Target Development Standards* (2016)
* Joint Publication 2-0 – *Joint Intelligence* (2013)
* Joint Publication 3-60 – *Joint Targeting* (2018)
* *Multi-Service Tactics, Techniques, and Procedures for Air Control Communication* (2024)
* Air Force Glossary (2021)
* Air Force Doctrine Publication 2-0 – *Intelligence* (2026)
* Air Force Doctrine Publication 3-01 – *Counterair Operations* (2023)
* Air Force Doctrine Publication 3-52 – *Airspace Control* (2025)
* Air Force Doctrine Publication 3-60 – *Targeting* (2026)
* Air Force Manual 13-1 – *Air Operations Center, Volume 3* (2024)
* Space Doctrine Publication 3-101 – *Targeting* (2024)
* *Joint Targeting School Student Guide* (2017)

---

## 6. Analytic Value and Limitations

### Analytic Support Capabilities
The ontology supports intelligence analysis by tracking target provenance and status throughout the Dynamic Targeting lifecycle. This enables analysts, Command and Control Battle Management (C2BM) operators, and automated systems to query:
* Where a target currently sits within the F2T2EA lifecycle.
* Its current status and what prerequisites are required to advance it to the next phase.
* Specific evidence supporting a target, historical command decisions, decision-makers, and intelligence gaps.
* Ad-hoc decisions and information, connecting them seamlessly into subsequent workflow steps.

### Current Limitations
* **Reattack Temporal Modeling:** Temporal intervals are not currently modeled to support instances where a reattack recommendation spawns a new iteration of a process.
* **Analyst Assessment vs Reality:** There is an inherent gap between analyst claims and ground truth. The ontology captures what analysts *believe* to be true based on available reporting, which may diverge from reality due to missing or low-fidelity intelligence.
* **Temporal Overlap Calculations:** While the ontology references temporal intervals (dwell time and engagement timelines) as inputs to calculate the target vulnerability window, native OWL cannot execute mathematical interval overlap calculations, and SWRL or SHACL rules have not yet been implemented to handle this.
* **Weapon & Engagement Scope:** The ontology is currently restricted to single-weapon, kinetic engagement scenarios. It does not yet support multi-weapon engagements or non-kinetic effects.
* **Strict Linear Sequencing:** The model enforces strict `precedes` relationships across phases. While doctrinally accurate, this limits operational flexibility; in practice, F2T2EA steps are frequently truncated, executed in parallel, or skipped to balance operational tempo against risk.

### Roadmap for Further Development
1. **Temporal Indexing:** Anchor the entire ontology—including processes and role realizations—to explicit temporal states.
2. **Reversible Target States:** Tying state changes to temporal intervals will allow target roles and states to be revoked or reversed. Currently, once a role or state is gained, it remains permanently realized in the material entity.
3. **Information Content Entity (ICE) Extensions:** Expand ICE classes to capture granular sensor output types, structured analyst assessment confidence levels (aligning with Intelligence Community Directive [ICD] standards), and related metadata.

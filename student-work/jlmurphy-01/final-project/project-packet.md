# 1. Intelligence-Analysis Problem Statement

Dynamic Targeting lacks a shared model of the process, detailing the necessary inputs and outputs, decisions, and entities involved, making it difficult to track the progress and status of target from first detection to final assessment of the engagement.

# 2. Scope Statement

This domain ontology represents the Dynamic Target process’s six steps (Find, Fix, Track, Target, Engage, and Assess). It is designed as a process and product ontology that captures the status, decisions, and information about a target as it traverses this process. Focusing on the necessary outputs and inputs to each process and phase. Out of scope are specific weapon system classes and details about classified systems.

# 3. Competency Questions or Intended Analytic Uses

## Find Phase
* What evidence establishes hostile, neutral, or friendly allegiance, and does the entity present a potential military threat or mission relevance?

## Fix Phase
* What is the doctrinal standard for PID in this mission/ROE environment, what multi-source or correlated evidence supports it, and who holds PID approval authority (e.g., SIDO or designated authority)?
* How accurate is the target's location (e.g., horizontal/vertical error such as CE90/LE90, coordinate mensuration quality, and datum/reference frame), and is it sufficient for the intended weaponeering or sensor cueing?
* What is its dwell time versus time-sensitive/dynamic vulnerability window, and how does that compare to kill-chain/engagement timelines?

## Track
* Is the track current, accurate, and timely enough to support Target validation, weaponeering, and engagement decision-making?

## Target
* Does engaging the target satisfy distinction, proportionality, military necessity, and applicable Rules of Engagement (ROE) / Special Instructions (SPINS)?
* Which munition, delivery profile, fuzing, and Desired Point of Impact (DPI/JDPI) achieve the required effect, and what is the Collateral Damage Estimate (CDE) relative to collateral damage thresholds and approval authority?
* Which friendly platform/weapon system is available and appropriately tasked, and who holds engagement/strike approval authority (e.g., CCO or delegated commander) under current conditions?

## Engage
* Is a valid, current engagement order/clearance in place, and are all pre-release checks (location, track currency, ROE/CDE conditions, deconfliction) verified at the moment of execution?
* How was the engagement executed?
* What immediate reporting (such as inflight/execution reports) is captured, and what observations are passed immediately to Assess?

## Assess
* Did the weapon/effect reach the intended aimpoint/target at the expected time, or did miss distance, fuzing, or target movement affect the outcome (BHA)?
* What physical damage occurred to the target/aimpoint, and to what extent is the target's functional capability (mission performance) degraded, neutralized, or destroyed relative to the commander's desired effect (BDA)?
* Is the desired effect achieved, or is a reattack, retasking, or shift to another phase/target required?

## General
* What is the target status of the entity at any given time, and how has it changed over the workflow?

# 4. Modeling Documentation

Explain the most important:

## Classes:
* **Target, Dynamic Target, Engaged Target classes** - These defined classes are tied to specific necessary criteria that define when a material entity is designated a Dynamic Target or an Engaged Target. Analyst often use Target, Dynamic Target, and Engaged Target synonymously with the material entity they are concerned with. Extending the defined class Target allows for conceptual-based queries that will feel more natural to the analyst versus asking about a Target Role. Or having them manually track or reconstruct the complex relationships that describe these states.
* **Process Classes** – The ontology purposefully decomposes the dynamic targeting cycle into granular sub-process that support their parent process. Instead of treating each phase as an all-encompassing process, the sub-process let us tie the agents, authority roles, and information necessary for each step. It captures target and decision provenance, temporal sequencing.

## Roles
* **Authority Roles** – These roles are very important to model. They not only say who can make a decision but also allow us to record who made that decision. This is important evidence to capture in order to audit good and bad target engagements. Additionally, roles like Target Engagement Authority are often delegated downward and inhere in multiple persons. Again, this makes understanding who holds those authorities easier. It also allows us to check for compliance, checking to make sure that someone who is an agent of an engagement actually had the proper authorities.
* **Target Roles** – These roles serve a target designations to represent its status as it moves across the F2T2EA process. A target is not always a target. So these progressive roles allow us to capture its contextual state based on the intelligence received and based on the command decisions about that entity. But is also allows for the roles to be removed without distorting the underlying identity of the entity. A tank can be a target in one moment, and then not be a target at a later point in time depending on how the operation progresses.

# 5. Sources and Reused Content

* Basic Formal Ontology (Reused)
* Common Core Ontology (Reused)
* DoD Dictionary (2018)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3162.02A – Methodology for Combat Assessment (2021)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3505.01E – Target Coordinate Mensuration Certification and Program Accreditation – (2024)
* Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 3370.-1B – Target Development Standards (2016)
* Joint Publication 2-0 – Joint Intelligence (2013)
* Joint Publication 3-60 – Joint Targeting (2018)
* Multi-Service Tactics, Techniques, and Procedures for Air Control Communication (2024)
* Air Force Glossary (2021)
* Air Force Doctrine Publication 2-0 – Intelligence (2026)
* Air Force Doctrine Publication 3-01 – Counterair Operations (2023)
* Air Force Doctrine Publication 3-52 – Airspace Control (2025)
* Air Force Doctrine Publication 3-60 – Targeting (2026)
* Air Force Manual 13-1 – Air Operations Center, Volume 3 (2024)
* Space Doctrine Publication 3-101 – Targeting (2024)
* Joint Targeting School Student Guide (2017)
* An Overview of Common Core Ontologies (2019)
* Best Practices of Ontology Development (2016)
* Arp, R., & Smith, B. (2008). Function, Role, and Disposition in Basic Formal Ontology. Nature Precedings. https://doi.org/10.1038/npre.2008.1941.1
* Donohue, B. (n.d.). Modeling Information with the Common Core Ontologies.
* Durkin, M. R., & Wright, P. H. (n.d.). BRYAN L. BABICH K. R. ARBOGAST.
* Jensen, M., De Colle, G., Kindya, S., More, C., Cox, A. P., & Beverley, J. (2024). The Common Core Ontologies. In C. Trojahn, D. Porello, & P. P. F. Barcelos (Eds.), Formal Ontology in Information Systems. IOS Press. https://doi.org/10.3233/FAIA241292
* Kasmier, D., Merrell, E., Kelly, R., Smith, B., Heisey, C., Maki, E., Brittain, M., Ankner, R., & Bush, K. (n.d.). Ontology of Plays for Autonomous Teaming and Collaboration.
* Neuhaus, F. (2025). Dispositions and Roles of Generically Dependent Entities (Version 2). arXiv. https://doi.org/10.48550/ARXIV.2506.17085
* Rudnicki, R. (n.d.). An Overview of the Common Core Ontologies.
* Spear, A. D., Ceusters, W., & Smith, B. (2016). Functions in Basic Formal Ontology. Applied Ontology, 11(2), 103–128. https://doi.org/10.3233/AO-160164

# 6. Analytic Value and Limitations

## How the ontology could support intelligence analysis:
* Track Target Provenance and Status during the Dynamic Targeting process lifecycle. This will let analyst, C2BM operators, and systems query and understand where a target is within the F2T2EA lifecycle. Its status and what might be necessary to move it forward. It will let decision makers retrieve specific evidence about a target, decisions, and who made those decisions. gaps. Finally, it will capture information and decision that are conducted adhoc and connect them to the next steps.

## Limitations:
* Temporal Intervals are not modeled to support when reattack recommendation creates new instance of a process.
* There is a gap between analyst claims and reality. The ontology captures what they analyst believes to be true based on the information available but these beliefs may not always represent reality due to various factors, like the lack of reporting or lack of fidelity of reporting.
* The ontology references temporal intervals (dwell time and engagement timelines) these are inputs into the target vulnerability window, which is a calculates the time overlap of these two intervals. However, OWL cannot perform these calculations. These calculations are not implemented through SHACL rules.
* The ontology right now is restricted to a single kinetic weapon scenario. But it is more realistic that there will be several weapons per engagement. And it does not model non-kinetic engagements.
* The ontology uses strict “precedes” sequencing. This is a strict doctrinal implementation and limits flexibility in the whole of the process. In reality, the F2T2EA is not always a linear process. Sometimes steps are skipped and/or truncated in the interest of operational benefit versus risk.
* The ontology is restricted to a single kinetic weapon scenario.

## Further Development
* The whole of the ontology needs (processes, role realization, etc.) to temporal states.
* Similar to the previous comment, state changes need to be tied to temporal intervals. This would allow for reversal of target states. Right now once a role or state is gained, it will stay realized in the material entity.
* The Information Content Entity classes should be extended to capture the different types of sensor outputs, analyst assessment confidences (bringing it in line with Intelligence Community Directive issuances), and other related information.

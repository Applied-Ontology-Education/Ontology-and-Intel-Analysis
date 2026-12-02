## Assignment
Final Project

## Project
Dynamic Targeting Ontology

## Summary
This is a domain ontology addressing the Dynamic Targeting process. It details order of the Find, Fix, Track, Target, Engage, and Assess processes, necessary inputs and outputs, decisions, agents and entities involved in each phase of the process.

## Files
student-work/jlmurphy-01/readme.md\
student-work/jlmurphy-01/final-project/Dynamic_Targeting.ttl\
student-work/jlmurphy-01/final-project/project-packet.md

## Validation
* Ran HERMIT reasoner which showed no issues or errors.
* Built individuals, ran the HERMIT reasoner, and checked the validity of the inferences it produced.
* Conducted validation with OBO ROBOT and received no errors.

## Known Limitations
* Temporal Intervals are not modeled to support when reattack recommendation creates new instance of a process.
* There is a gap between analyst claims and reality. The ontology captures what they analyst believes to be true based on the information available but these beliefs may not always represent reality due to various factors, like the lack of reporting or lack of fidelity of reporting.
* The ontology references temporal intervals (dwell time and engagement timelines) these are inputs into the target vulnerability window, which is a calculates the time overlap of these two intervals. However, OWL cannot perform these calculations. These calculations are not implemented through
* The ontology right now is restricted to a single kinetic weapon scenario. But it is more realistic that there will be several weapons per engagement. And it does not model non-kinetic engagements.


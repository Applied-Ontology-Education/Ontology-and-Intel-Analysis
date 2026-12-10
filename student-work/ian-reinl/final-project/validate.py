import sys, glob, os, rdflib, copy, tempfile
from rdflib import Namespace, Literal, URIRef
from rdflib.namespace import RDF, XSD, OWL
import sys
D=sys.argv[1] if len(sys.argv)>1 else "."
FVO=Namespace("http://www.example.org/fvo/"); EX=Namespace("http://www.example.org/fvo/data/")
OBO=Namespace("http://purl.obolibrary.org/obo/"); CCO=Namespace("https://www.commoncoreontologies.org/")
files=[f"{D}/imports/bfo-core.ttl",f"{D}/imports/cco-extract.ttl",f"{D}/imports/reused-terms.ttl",f"{D}/fvo.ttl",f"{D}/fvo-scenarios.ttl"]
g=rdflib.Graph()
for f in files: g.parse(f)
# merged file: drop owl:imports so it is self-contained
g.remove((None,OWL.imports,None))
g.serialize(f"{D}/fvo-merged.ttl",format="turtle")
print("merged triples:",len(g))
# conformance checks
P="PREFIX obo:<http://purl.obolibrary.org/obo/> PREFIX cco:<https://www.commoncoreontologies.org/> PREFIX fvo:<http://www.example.org/fvo/> PREFIX argo:<http://www.github/argumentsontology/> "
print("processes occupying an instant:",list(g.query(P+"SELECT (COUNT(*) AS ?n) WHERE {?p obo:BFO_0000199 ?t . ?t a obo:BFO_0000203}"))[0][0])
print("uses of deprecated CCO props:",sum(1 for p in [CCO.ont00001765,CCO.ont00001767,CCO.ont00001773] for _ in g.triples((None,p,None))))
print("timestamps without time zone:",sum(1 for _,_,o in g.triples((None,FVO.has_timestamp_value,None)) if not str(o).endswith(("-05:00","-06:00","Z"))))
print("attempts without prompt:",list(g.query(P+"SELECT (COUNT(*) AS ?n) WHERE {?v a fvo:VerificationAttempt FILTER NOT EXISTS {?v cco:ont00001986 ?p . ?p a fvo:VerificationPrompt}}"))[0][0])
# completeness: axioms are open-world, so check that the data actually asserts what they require
checks={
 "change acts without an account record participant":"SELECT (COUNT(*) AS ?n) WHERE {?c a fvo:ContactDetailChangeAct FILTER NOT EXISTS {?c obo:BFO_0000057 ?r . ?r a fvo:AccountRecord}}",
 "card uses without an agent":"SELECT (COUNT(*) AS ?n) WHERE {?u a fvo:CardUseAct FILTER NOT EXISTS {?u cco:ont00001833 ?a}}",
 "card uses without a realized card user role":"SELECT (COUNT(*) AS ?n) WHERE {?u a fvo:CardUseAct FILTER NOT EXISTS {?u obo:BFO_0000055 ?r . ?r a fvo:CardUserRole}}",
 "account records not about a cardholder role":"SELECT (COUNT(*) AS ?n) WHERE {?a a fvo:AccountRecord FILTER NOT EXISTS {?a cco:ont00001808 ?r . ?r a fvo:CardholderRole}}",
 "account records without a contact number part":"SELECT (COUNT(*) AS ?n) WHERE {?a a fvo:AccountRecord FILTER NOT EXISTS {?a obo:BFO_0000178 ?c . ?c a fvo:ContactNumber}}",
 "identity propositions output by a reply to a prompt that names no one":"SELECT (COUNT(*) AS ?n) WHERE {?r a fvo:ResponseAct ; cco:ont00001986 ?p . ?p a fvo:IdentityProposition . ?v obo:BFO_0000117 ?r ; cco:ont00001986 ?pr . ?pr a fvo:VerificationPrompt FILTER NOT EXISTS {?pr cco:ont00001808 ?x . ?x a cco:ont00001262}}",
 "analyst acceptances with a sentence-content output":"SELECT (COUNT(*) AS ?n) WHERE {?a a argo:actofaccepting ; obo:BFO_0000055 ?r ; cco:ont00001986 ?o . ?r a fvo:AnalystRole . {?o a argo:sentencecontent} UNION {?o a argo:statement} UNION {?o a fvo:IdentityProposition} UNION {?o a fvo:CardUseAttribution}}",
 "analyst inferences without a sentence-content output":"SELECT (COUNT(*) AS ?n) WHERE {?i a argo:actofinferring ; obo:BFO_0000055 ?r . ?r a fvo:AnalystRole FILTER NOT EXISTS {?i cco:ont00001986 ?o . ?o a ?c FILTER(?c IN (fvo:IdentityProposition, fvo:CardUseAttribution, fvo:PurchaseConfirmation, fvo:PurchaseDenial, argo:statement))}}",
 "negating statements not about the same act as the statement they negate":"SELECT (COUNT(*) AS ?n) WHERE {?p argo:negates ?q FILTER NOT EXISTS {?p cco:ont00001808 ?x . ?q cco:ont00001808 ?x . ?x a ?t FILTER(?t IN (fvo:CardUseAct, fvo:ResponseAct, fvo:DisputeReport))}}",
 "acceptances or determinations with a verification prompt as input":"SELECT (COUNT(*) AS ?n) WHERE {?a cco:ont00001921 ?pr . ?pr a fvo:VerificationPrompt . {?a a argo:actofaccepting} UNION {?a a fvo:VerificationDetermination}}",
 "card use attributions not about a person and a card use":"SELECT (COUNT(*) AS ?n) WHERE {?p a fvo:CardUseAttribution FILTER NOT EXISTS {?p cco:ont00001808 ?x , ?u . ?x a cco:ont00001262 . ?u a fvo:CardUseAct}}",
 # case reviews: every analyst act (and authentication) is an occurrent part of a case review by the same analyst
 "analyst acts not part of a case review":"SELECT (COUNT(DISTINCT ?x) AS ?n) WHERE {{?x a argo:actofaccepting ; obo:BFO_0000055 ?r . ?r a fvo:AnalystRole} UNION {?x a argo:actofinferring ; obo:BFO_0000055 ?r . ?r a fvo:AnalystRole} UNION {?x a fvo:VerificationDetermination} UNION {?x a obo:IAO_0020023} FILTER NOT EXISTS {?rev a fvo:CaseReview ; obo:BFO_0000117 ?x}}",
 "verification determinations that realize no analyst role":"SELECT (COUNT(*) AS ?n) WHERE {?d a fvo:VerificationDetermination FILTER NOT EXISTS {?d obo:BFO_0000055 ?r . ?r a fvo:AnalystRole}}",
 "case review parts whose agent differs from the review's agent":"SELECT (COUNT(*) AS ?n) WHERE {?rev a fvo:CaseReview ; cco:ont00001833 ?a ; obo:BFO_0000117 ?x . ?x cco:ont00001833 ?b FILTER(?a != ?b)}",
 "case review parts that start before their review":"SELECT (COUNT(*) AS ?n) WHERE {?rev a fvo:CaseReview ; obo:BFO_0000117 ?x ; obo:BFO_0000199 ?tr . ?tr obo:BFO_0000222 ?sr . ?ir cco:ont00001916 ?sr . ?br obo:BFO_0000101 ?ir ; fvo:has_timestamp_value ?vr . ?x obo:BFO_0000199 ?tx . ?tx obo:BFO_0000222 ?sx . ?ix cco:ont00001916 ?sx . ?bx obo:BFO_0000101 ?ix ; fvo:has_timestamp_value ?vx FILTER(?vx < ?vr)}",
}
for k,q in checks.items(): print(f"{k}:",list(g.query(P+q))[0][0])
# undeclared IRIs
decl=set(g.subjects(RDF.type,None)); used=set()
for s,p,o in g:
    used.add(p)
    if isinstance(o,URIRef): used.add(o)
skip=("http://www.w3.org/","http://purl.org/dc","https://creativecommons","http://www.example.org/fvo/2026","http://www.example.org/fvo/data/2026","http://purl.obolibrary.org/obo/bfo/2020")
print("undeclared IRIs:",sorted(str(u) for u in used if u not in decl and not str(u).startswith(skip)))
# CQs
for q in sorted(glob.glob(f"{D}/queries/*.rq"))+sorted(glob.glob(f"{D}/tests/*.rq")):
    res=list(g.query(open(q).read()))
    print(f"\n== {os.path.basename(q)}: {len(res)} rows")
    for r in res: print("  ", " | ".join("" if v is None else str(v).split("/")[-1] for v in r))

"""HermiT checks for the FVO: consistency, unsatisfiable classes, inferred analyst acts, and negative tests.
Usage: python reasoner_tests.py [folder]   (needs rdflib and owlready2, which bundles HermiT; needs Java)"""
import sys, os, tempfile, rdflib, owlready2
from rdflib import Literal, URIRef
from rdflib.namespace import RDF, XSD, OWL

D = sys.argv[1] if len(sys.argv) > 1 else "."
FILES = ["imports/bfo-core.ttl", "imports/cco-extract.ttl", "imports/reused-terms.ttl", "fvo.ttl", "fvo-scenarios.ttl"]
FVO = "http://www.example.org/fvo/"; EX = "http://www.example.org/fvo/data/"
OBO = "http://purl.obolibrary.org/obo/"; CCO = "https://www.commoncoreontologies.org/"; ARGO = "http://www.github/argumentsontology/"
base = rdflib.Graph()
for f in FILES: base.parse(os.path.join(D, f))
base.remove((None, OWL.imports, None))

def run(extra=()):
    """Return (consistent, world) for the base data plus extra triples."""
    g = rdflib.Graph(); g += base
    for t in extra: g.add(t)
    path = os.path.join(tempfile.mkdtemp(), "fvo.nt"); g.serialize(path, format="nt")
    w = owlready2.World(); onto = w.get_ontology("file://" + path).load()
    try:
        with onto: owlready2.sync_reasoner_hermit([onto], infer_property_values=False, debug=0)
        return True, w
    except owlready2.OwlReadyInconsistentOntologyError:
        return False, w

U = lambda ns, n: URIRef(ns + n)
IBE, TS, RANK = U(CCO, "ont00000253"), U(FVO, "has_timestamp_value"), U(FVO, "has_confidence_rank")
OUTPUT, REALIZES, AGENT = U(CCO, "ont00001986"), U(OBO, "BFO_0000055"), U(CCO, "ont00001833")
T = lambda n: U(EX, "test_" + n)

ok, w = run()
unsat = [c for c in w.inconsistent_classes()]
print(f"1. ontology + scenario data: {'consistent' if ok else 'INCONSISTENT'} | unsatisfiable classes: {len(unsat)}")
for cls in ["AnalystAcceptance", "AnalystInference"]:
    members = sorted(i.name for i in w.search(type=w[FVO + cls]))
    print(f"   inferred {cls} (asserted only as ArgO {'act of accepting' if 'Accept' in cls else 'act of inferring'}): {members}")

tests = [
  ("confidence rank 0", False, [(T("e"), RDF.type, IBE), (T("e"), RANK, Literal(0))]),
  ("confidence rank 3", False, [(T("e"), RDF.type, IBE), (T("e"), RANK, Literal(3))]),
  ("control: confidence rank -1", True, [(T("e"), RDF.type, IBE), (T("e"), RANK, Literal(-1))]),
  ("timestamp without time zone", False, [(T("b"), RDF.type, IBE), (T("b"), TS, Literal("2026-09-01T10:00:00", datatype=XSD.dateTime))]),
  ("control: timestamp in UTC", True, [(T("b"), RDF.type, IBE), (T("b"), TS, Literal("2026-09-01T10:00:00Z", datatype=XSD.dateTime))]),
  ("act typed as both acceptance and determination", False,
     [(U(EX, "S2_call_acceptance"), RDF.type, U(FVO, "VerificationDetermination"))]),
  ("card use typed as card number", False, [(U(EX, "S2_card_use"), RDF.type, U(FVO, "CardNumber"))]),
  # New for the CQ9 revision: inference vs acceptance
  ("act typed as both analyst acceptance and act of inferring", False,
     [(U(EX, "S2_call_acceptance"), RDF.type, U(ARGO, "actofinferring"))]),
  ("analyst acceptance that outputs a statement", False,
     [(U(EX, "S2_call_acceptance"), OUTPUT, U(EX, "S2_card_use_attribution"))]),
  ("control: analyst's act of inferring that outputs a statement", True,
     [(T("inf"), RDF.type, U(ARGO, "actofinferring")), (T("inf"), REALIZES, U(EX, "Greg_analyst_role")),
      (T("inf"), AGENT, U(EX, "Greg")), (T("inf"), OUTPUT, U(EX, "S2_card_use_attribution"))]),
]
n = 2
for label, expect, extra in tests:
    ok, w = run(extra)
    num = "  " if label.startswith("control") else f"{n}."
    if not label.startswith("control"): n += 1
    note = ""
    if label.startswith("control: analyst's act"):
        note = " | classified as AnalystInference: " + str(any(i.name == "test_inf" for i in w.search(type=w[FVO + "AnalystInference"])))
    print(f"{num} {label} (expect {'consistent' if expect else 'INCONSISTENT'}) -> {'consistent' if ok else 'INCONSISTENT'}"
          f"{'' if ok == expect else '   <-- UNEXPECTED'}{note}")

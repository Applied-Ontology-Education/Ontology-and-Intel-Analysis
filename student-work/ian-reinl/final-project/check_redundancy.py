"""Find modeling redundancies Protégé displays as duplicates: a class asserted under both a parent and that
parent's ancestor, repeated labels or definitions, redundant individual types. Usage: python check_redundancy.py [folder]"""
import sys, rdflib
from rdflib.namespace import RDF,RDFS,OWL
from collections import defaultdict
D=sys.argv[1] if len(sys.argv)>1 else "."
SK="http://www.w3.org/2004/02/skos/core#definition"; IAO="http://purl.obolibrary.org/obo/IAO_0000115"
files=[f"{D}/{x}" for x in ["imports/bfo-core.ttl","imports/cco-extract.ttl","imports/reused-terms.ttl","fvo.ttl","fvo-scenarios.ttl"]]
g=rdflib.Graph(); src=defaultdict(set); per={}
for f in files:
    h=rdflib.Graph(); h.parse(f); g+=h; per[f]=h
    for s,o in h.subject_objects(RDFS.subClassOf):
        if isinstance(o,rdflib.URIRef): src[(s,o)].add(f.split('/')[-1])
lab=lambda u: f"{g.value(u,RDFS.label)} ({str(u).split('/')[-1]})"
def parents(rel):
    d={}
    for s,o in g.subject_objects(rel):
        if isinstance(s,rdflib.URIRef) and isinstance(o,rdflib.URIRef): d.setdefault(s,set()).add(o)
    return d
def ancestors(d,c):
    out,stack=set(),list(d.get(c,()))
    while stack:
        p=stack.pop()
        if p not in out: out.add(p); stack+=list(d.get(p,()))
    return out
sup=parents(RDFS.subClassOf); sp=parents(RDFS.subPropertyOf)
print("== redundant asserted superclasses")
for c,ps in sup.items():
    for p in ps:
        via=[lab(q) for q in ps if q!=p and p in ancestors(sup,q)]
        if via: print(f"  {lab(c)} subClassOf {lab(p)} [{', '.join(sorted(src[(c,p)]))}] already implied via {via}")
print("== redundant subPropertyOf")
for c,ps in sp.items():
    for p in ps:
        if any(p in ancestors(sp,q) for q in ps if q!=p): print("  ",lab(c),"->",lab(p))
print("== entities with more than one label or definition")
for prop,name in [(RDFS.label,"label"),(rdflib.URIRef(SK),"skos:definition"),(rdflib.URIRef(IAO),"IAO definition")]:
    cnt={}
    for s,o in g.subject_objects(prop): cnt.setdefault(s,[]).append(o)
    for s,v in cnt.items():
        if len(v)>1: print(f"  {name} x{len(v)}: {str(s).split('/')[-1]}: {[str(x)[:80] for x in v]}")
print("== individuals typed with a class and also its superclass")
for i in set(g.subjects(RDF.type,OWL.NamedIndividual)):
    ts={t for t in g.objects(i,RDF.type) if t!=OWL.NamedIndividual}
    for t in ts:
        if any(t in ancestors(sup,u) for u in ts if u!=t): print("  ",str(i).split('/')[-1],lab(t))
print("== classes whose asserted parents differ between files")
for c in set(g.subjects(RDF.type,OWL.Class)):
    if not isinstance(c,rdflib.URIRef): continue
    d={f.split('/')[-1]:sorted(str(o).split('/')[-1] for o in h.objects(c,RDFS.subClassOf) if isinstance(o,rdflib.URIRef)) for f,h in per.items() if (c,RDF.type,OWL.Class) in h}
    if len(d)>1 and len({tuple(v) for v in d.values()})>1: print("  ",lab(c),d)

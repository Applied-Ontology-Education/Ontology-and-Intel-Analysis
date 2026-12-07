"""
DRV validation suite (with native owl:imports resolution via catalog-v001.xml).

Run from anywhere:
    python scripts/validate.py              # resolves owl:imports closure (BFO 2020 + CCO 2.0 + DRV + examples) + SHACL
    python scripts/validate.py --with-cco   # also checks consistency against ALL 12 CCO + BFO 2020 modules

What it does:
  1. parse ontology/catalog-v001.xml and recursively resolve every owl:imports IRI
  2. run the HermiT OWL reasoner (via owlready2; needs Java) and check consistency
  3. check every row of tests/expected-inferences.csv and tests/expected-subsumptions.csv
  4. run every SPARQL competency question in queries/ and compare to tests/expected/
  5. confirm every file in tests/negative/ makes the imported ontology INCONSISTENT in OWL
  6. run SHACL validation (validation/drv-shapes.shacl.ttl) on the reasoned graph and
     confirm every file in tests/shacl-negative/ is REJECTED by SHACL
  7. write validation/validation-report.md and ontology/drv-merged.owl (for Protégé)

Exit code 0 = everything passed.

Requirements: Python 3.10+, `pip install rdflib owlready2 pyshacl`, Java 8+ on PATH.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import pyshacl
import rdflib
from rdflib import OWL, RDF, URIRef

import owlready2

ROOT = Path(__file__).resolve().parent.parent
ONT = ROOT / "ontology"
QUERIES = ROOT / "queries"
TESTS = ROOT / "tests"
IMPORTS = ROOT / "imports"
CATALOG = ONT / "catalog-v001.xml"
SHAPES = ROOT / "validation" / "drv-shapes.shacl.ttl"

PREFIXES = {
    "drv": "https://github.com/CBP1012/Ontology-and-Intel-Analysis/drv#",
    "ex": "https://github.com/CBP1012/Ontology-and-Intel-Analysis/drv/examples#",
    "cco": "https://www.commoncoreontologies.org/",
    "obo": "http://purl.obolibrary.org/obo/",
}


# ---------------------------------------------------------------- helpers
def local(term) -> str:
    s = str(term)
    for sep in ("#", "/"):
        if sep in s:
            s = s.rsplit(sep, 1)[1]
    return s


def expand(curie: str) -> str:
    pfx, name = curie.split(":", 1)
    return PREFIXES[pfx] + name


def load_catalog(catalog_path: Path = CATALOG) -> dict[str, Path]:
    """Read OASIS XML catalog-v001.xml mapping ontology IRIs to local files."""
    ns = {"c": "urn:oasis:names:tc:entity:xmlns:xml:catalog"}
    tree = ET.parse(catalog_path)
    mapping: dict[str, Path] = {}
    for elem in tree.findall(".//c:uri", ns):
        name = elem.attrib.get("name")
        uri = elem.attrib.get("uri")
        if name and uri:
            mapping[name] = (catalog_path.parent / uri).resolve()
    return mapping


def resolve_closure(entry_files: list[Path], catalog: dict[str, Path]) -> tuple[rdflib.Graph, list[Path]]:
    """Recursively parse entry_files and all transitive owl:imports via catalog-v001.xml."""
    g = rdflib.Graph()
    visited: set[Path] = set()
    ordered: list[Path] = []
    queue: list[Path] = [p.resolve() for p in entry_files]

    while queue:
        path = queue.pop(0)
        if path in visited:
            continue
        visited.add(path)
        ordered.append(path)
        sub = rdflib.Graph().parse(path)
        for imp in sub.objects(None, OWL.imports):
            iri = str(imp)
            if iri not in catalog:
                raise FileNotFoundError(
                    f"owl:imports <{iri}> (from {path.name}) not found in {CATALOG.name}."
                )
            target = catalog[iri]
            if not target.exists():
                raise FileNotFoundError(
                    f"Catalog target {target} for <{iri}> does not exist. Run `python scripts/fetch_imports.py`."
                )
            if target not in visited:
                queue.append(target)
        for t in sub:
            g.add(t)

    # Strip owl:imports from the merged graph passed to HermiT so it does not fetch over HTTP
    g.remove((None, OWL.imports, None))
    return g, ordered


def load_graph(files) -> rdflib.Graph:
    g = rdflib.Graph()
    for f in files:
        g.parse(f)
    g.remove((None, OWL.imports, None))
    return g


def reason(g: rdflib.Graph):
    """Run HermiT. Returns (consistent: bool, world or None, seconds)."""
    world = owlready2.World()
    with tempfile.NamedTemporaryFile("wb", suffix=".nt", delete=False) as tmp:
        tmp.write(g.serialize(format="nt", encoding="utf-8"))
        path = tmp.name
    onto = world.get_ontology("urn:drv-validation")
    with open(path, "rb") as fh:
        onto.load(fileobj=fh, format="ntriples")
    t0 = time.time()
    try:
        with onto:
            owlready2.sync_reasoner_hermit(world, infer_property_values=False, debug=0)
        return True, world, time.time() - t0
    except owlready2.OwlReadyInconsistentOntologyError:
        return False, None, time.time() - t0
    finally:
        Path(path).unlink(missing_ok=True)


def materialize_types(g: rdflib.Graph, world) -> rdflib.Graph:
    """Copy of g plus every inferred (direct and indirect) rdf:type of every individual."""
    out = rdflib.Graph()
    for t in g:
        out.add(t)
    for ind in world.individuals():
        for c in ind.INDIRECT_is_a:
            iri = getattr(c, "iri", None)
            if iri and iri != str(OWL.Thing):
                out.add((URIRef(ind.iri), RDF.type, URIRef(iri)))
    return out


# ---------------------------------------------------------------- checks
def check_inferences(world) -> list[tuple]:
    rows = []
    with open(TESTS / "expected-inferences.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            ind = world[PREFIXES["ex"] + r["individual"]]
            cls = world[PREFIXES["drv"] + r["class"]]
            want = r["expected"].strip().lower() == "true"
            if ind is None or cls is None:  # a typo must FAIL, never pass silently
                rows.append((r["individual"], r["class"], want, "NOT FOUND", False, r["why"]))
                continue
            got = cls in ind.INDIRECT_is_a
            rows.append((r["individual"], r["class"], want, got, got == want, r["why"]))
    return rows


def check_subsumptions(world) -> list[tuple]:
    rows = []
    with open(TESTS / "expected-subsumptions.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            sub, sup = world[expand(r["subclass"])], world[expand(r["superclass"])]
            want = r["expected"].strip().lower() == "true"
            if sub is None or sup is None:
                rows.append((r["subclass"], r["superclass"], want, "NOT FOUND", False, r["why"]))
                continue
            got = sup in sub.ancestors()
            rows.append((r["subclass"], r["superclass"], want, got, got == want, r["why"]))
    return rows


def run_cqs(g: rdflib.Graph) -> list[dict]:
    results = []
    for q in sorted(QUERIES.glob("cq*.rq")):
        text = q.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        res = g.query(text)
        got = {tuple(local(v) if v is not None else "" for v in row) for row in res}
        exp_file = TESTS / "expected" / (q.stem + ".csv")
        with open(exp_file, newline="", encoding="utf-8") as fh:
            reader = csv.reader(fh)
            header = next(reader)
            want = {tuple(r) for r in reader if r}
        results.append(dict(name=q.stem, title=title, header=header, got=got, want=want, ok=got == want))
    return results


def run_negative_tests(base_tbox: rdflib.Graph) -> list[tuple]:
    rows = []
    for f in sorted((TESTS / "negative").glob("*.ttl")):
        desc = f.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        g = rdflib.Graph()
        for t in base_tbox:
            g.add(t)
        g.parse(f)
        g.remove((None, OWL.imports, None))
        consistent, _, _ = reason(g)
        rows.append((f.name, desc, not consistent))
    return rows


def run_shacl_checks(reasoned_graph: rdflib.Graph, tbox_graph: rdflib.Graph) -> tuple[tuple[bool, str], list[tuple]]:
    shacl_g = rdflib.Graph().parse(SHAPES)
    conforms, _, report_text = pyshacl.validate(
        data_graph=reasoned_graph,
        shacl_graph=shacl_g,
        ont_graph=tbox_graph,
        inference="rdfs",
    )
    neg_rows = []
    for f in sorted((TESTS / "shacl-negative").glob("*.ttl")):
        desc = f.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        bad_g = rdflib.Graph().parse(f)
        bad_conforms, _, _ = pyshacl.validate(
            data_graph=bad_g,
            shacl_graph=shacl_g,
            ont_graph=tbox_graph,
            inference="rdfs",
        )
        neg_rows.append((f.name, desc, not bad_conforms))
    return (bool(conforms), report_text), neg_rows


def check_with_all_cco(catalog: dict[str, Path]) -> tuple[bool, str]:
    files = sorted(IMPORTS.glob("*.ttl"))
    if not files:
        return False, "imports/ is empty: run `python scripts/fetch_imports.py` first."
    g, _ = resolve_closure(files + [ONT / "drv-examples.ttl"], catalog)
    consistent, _, secs = reason(g)
    n_classes = len({s for s in g.subjects(RDF.type, OWL.Class) if isinstance(s, URIRef)})
    if not consistent:
        return False, f"INCONSISTENT when merged with all CCO + BFO modules ({n_classes} classes)."
    return True, f"Consistent when merged with all 12 CCO + BFO 2020 modules ({n_classes} named classes, HermiT {secs:.1f}s)."


# ---------------------------------------------------------------- report
def mark(ok: bool) -> str:
    return "PASS" if ok else "**FAIL**"


def write_report(path, consistent, secs, stats, imported_files, inf, sub, cqs, neg, shacl_pos, shacl_neg, cco_result):
    L = []
    L.append("# DRV validation report\n")
    L.append(f"_Generated by `scripts/validate.py` on {dt.date.today().isoformat()}. Do not edit by hand: re-run the script._\n")
    total = len(inf) + len(sub) + len(cqs) + len(neg) + 1 + 1 + len(shacl_neg) + (1 if cco_result else 0)
    passed = (
        sum(r[4] for r in inf)
        + sum(r[4] for r in sub)
        + sum(c["ok"] for c in cqs)
        + sum(r[2] for r in neg)
        + int(consistent)
        + int(shacl_pos[0])
        + sum(r[2] for r in shacl_neg)
        + (int(cco_result[0]) if cco_result else 0)
    )
    L.append(f"**Result: {passed} / {total} checks passed.**\n")
    L.append("| Check | Result |\n|---|---|")
    L.append(f"| Ontology consistent (HermiT, full `owl:imports` closure) | {mark(consistent)} ({secs:.1f}s) |")
    L.append(f"| Expected individual classifications | {sum(r[4] for r in inf)} / {len(inf)} |")
    L.append(f"| Expected class subsumptions | {sum(r[4] for r in sub)} / {len(sub)} |")
    L.append(f"| Competency questions answered correctly | {sum(c['ok'] for c in cqs)} / {len(cqs)} |")
    L.append(f"| OWL negative tests correctly rejected | {sum(r[2] for r in neg)} / {len(neg)} |")
    L.append(f"| SHACL conformance (GREY HARBOR scenario) | {mark(shacl_pos[0])} |")
    L.append(f"| SHACL negative tests correctly rejected | {sum(r[2] for r in shacl_neg)} / {len(shacl_neg)} |")
    if cco_result:
        L.append(f"| Consistency with all 12 CCO + BFO 2020 modules | {mark(cco_result[0])} |")
    L.append("")
    L.append(
        f"Size (resolved `owl:imports` closure): {stats['classes']} named classes "
        f"({stats['drv_classes']} DRV-defined/declared), {stats['props']} object properties "
        f"({stats['drv_props']} DRV), {stats['inds']} individuals, {stats['triples']} triples.\n"
    )
    L.append("Resolved `owl:imports` files: " + ", ".join(f"`{p.name}`" for p in imported_files) + ".\n")
    if cco_result:
        L.append(f"Full-CCO check: {cco_result[1]}\n")

    L.append("## 1. Individual classifications inferred by the reasoner\n")
    L.append("Nothing in `drv-examples.ttl` is typed with a defined class. Every `true` below is an inference.\n")
    L.append("| Individual | Class | Expected | Inferred | Result | Why |\n|---|---|---|---|---|---|")
    for i, c, w, g, ok, why in inf:
        L.append(f"| {i} | {c} | {w} | {g} | {mark(ok)} | {why} |")
    L.append("\n## 2. Class subsumptions\n")
    L.append("| Subclass | Superclass | Expected | Inferred | Result | Why |\n|---|---|---|---|---|---|")
    for s, p, w, g, ok, why in sub:
        L.append(f"| {s} | {p} | {w} | {g} | {mark(ok)} | {why} |")
    L.append("\n## 3. Competency questions (SPARQL over the reasoned graph)\n")
    for c in cqs:
        L.append(f"### {c['name']}: {mark(c['ok'])}\n")
        L.append(f"{c['title']}\n")
        L.append("| " + " | ".join(c["header"]) + " |")
        L.append("|" + "---|" * len(c["header"]))
        for row in sorted(c["got"]):
            L.append("| " + " | ".join(row) + " |")
        if not c["ok"]:
            L.append(f"\nMissing: {sorted(c['want'] - c['got'])}  \nUnexpected: {sorted(c['got'] - c['want'])}")
        L.append("")
    L.append("## 4. OWL negative tests (each must make the imported ontology inconsistent)\n")
    L.append("| File | What it tries | Rejected? |\n|---|---|---|")
    for f, d, ok in neg:
        L.append(f"| {f} | {d} | {mark(ok)} |")
    L.append("\n## 5. SHACL validation (`validation/drv-shapes.shacl.ttl`)\n")
    L.append(f"Scenario conformance: **{mark(shacl_pos[0])}**\n")
    if not shacl_pos[0]:
        L.append("```text\n" + shacl_pos[1].strip() + "\n```\n")
    L.append("| File | What it tries (closed-world completeness / cardinality) | Rejected? |\n|---|---|---|")
    for f, d, ok in shacl_neg:
        L.append(f"| {f} | {d} | {mark(ok)} |")
    L.append("")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return passed, total


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--with-cco", action="store_true", help="also test consistency with all 12 CCO + BFO 2020 modules")
    args = ap.parse_args()

    catalog = load_catalog()
    print("1/7 resolving owl:imports closure via catalog-v001.xml ...")
    g, imported_files = resolve_closure([ONT / "drv-examples.ttl"], catalog)
    tbox_g, _ = resolve_closure([ONT / "drv-cco-alignment.ttl"], catalog)
    merged = ONT / "drv-merged.owl"
    g.serialize(merged, format="xml")

    all_classes = {s for s in g.subjects(RDF.type, OWL.Class) if isinstance(s, URIRef)}
    all_props = {s for s in g.subjects(RDF.type, OWL.ObjectProperty) if isinstance(s, URIRef)}
    stats = dict(
        classes=len(all_classes),
        drv_classes=sum(1 for c in all_classes if str(c).startswith(PREFIXES["drv"])),
        props=len(all_props),
        drv_props=sum(1 for p in all_props if str(p).startswith(PREFIXES["drv"])),
        inds=len(set(g.subjects(RDF.type, OWL.NamedIndividual))),
        triples=len(g),
    )
    print(f"    resolved {len(imported_files)} files ({stats['classes']} classes, {stats['triples']} triples)")

    print("2/7 reasoning with HermiT ...")
    consistent, world, secs = reason(g)
    print(f"    consistent = {consistent} ({secs:.1f}s)")
    if not consistent:
        print("Ontology is inconsistent: fix this before anything else.")
        return 1

    print("3/7 checking expected inferences ...")
    inf, sub = check_inferences(world), check_subsumptions(world)

    print("4/7 running competency questions ...")
    reasoned = materialize_types(g, world)
    cqs = run_cqs(reasoned)

    print("5/7 running OWL negative tests (against full owl:imports TBox) ...")
    neg = run_negative_tests(tbox_g)

    print("6/7 running SHACL validation ...")
    shacl_pos, shacl_neg = run_shacl_checks(reasoned, tbox_g)
    print(f"    SHACL scenario conforms = {shacl_pos[0]}, negative tests rejected = {sum(r[2] for r in shacl_neg)}/{len(shacl_neg)}")

    cco_result = None
    if args.with_cco:
        print("    + checking against all 12 CCO + BFO 2020 modules ...")
        cco_result = check_with_all_cco(catalog)
        print("    " + cco_result[1])

    print("7/7 writing report ...")
    report = ROOT / "validation" / "validation-report.md"
    passed, total = write_report(report, consistent, secs, stats, imported_files, inf, sub, cqs, neg, shacl_pos, shacl_neg, cco_result)

    for i, c, w, gg, ok, _ in inf + sub:
        if not ok:
            print(f"    FAIL inference: {i} -> {c}: expected {w}, got {gg}")
    for c in cqs:
        if not c["ok"]:
            print(f"    FAIL {c['name']}: missing {sorted(c['want'] - c['got'])}, unexpected {sorted(c['got'] - c['want'])}")
    for f, _, ok in neg:
        if not ok:
            print(f"    FAIL OWL negative test not rejected: {f}")
    if not shacl_pos[0]:
        print("    FAIL SHACL conformance:\n" + shacl_pos[1])
    for f, _, ok in shacl_neg:
        if not ok:
            print(f"    FAIL SHACL negative test not rejected: {f}")
    print(f"\nRESULT: {passed}/{total} checks passed. Report: {report.relative_to(ROOT)}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())

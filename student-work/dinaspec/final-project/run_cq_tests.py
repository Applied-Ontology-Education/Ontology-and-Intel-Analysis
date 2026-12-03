import rdflib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCENARIO_FILE = BASE_DIR / "scenarios" / "maritime-sanctions-evasion-scenario.ttl"

QUERY_FILES = [
    ("CQ1: Which vessels participated in a ship-to-ship transfer?",
     BASE_DIR / "queries" / "cq1_sparql.rq"),
    ("CQ2: Which vessels had an AIS gap longer than 48 hours?",
     BASE_DIR / "queries" / "cq2_sparql.rq"),
    ("CQ3: Which vessels had an AIS gap within 72h of an identity/flag change?",
     BASE_DIR / "queries" / "cq3_sparql.rq"),
    ("CQ4: Which vessels did an STS transfer during their own AIS gap?",
     BASE_DIR / "queries" / "cq4_sparql.rq"),
    ("CQ5: Which vessels show the full sequence within a 7-day window?",
     BASE_DIR / "queries" / "cq5_sparql.rq"),
]


def clean(value):
    """Turn an rdflib term into plain, readable text."""
    if value is None:
        return ""
    text = str(value)
    if "#" in text:
        text = text.rsplit("#", 1)[-1]
    return text


g = rdflib.Graph()
g.parse(SCENARIO_FILE, format="turtle")

print("=" * 70)
print("MARITIME SANCTIONS EVASION — COMPETENCY QUESTION TESTS")
print("=" * 70)
print(f"Loaded {len(g)} triples from {SCENARIO_FILE.name}\n")

for question, path in QUERY_FILES:
    print("-" * 70)
    print(question)
    print(f"({path.name})")
    print("-" * 70)

    if not path.exists():
        print("  QUERY FILE NOT FOUND\n")
        continue

    try:
        rows = list(g.query(path.read_text(encoding="utf-8")))
    except Exception as error:
        print(f"  QUERY ERROR: {error}\n")
        continue

    if not rows:
        print("  No vessels matched.\n")
        continue

    print(f"  {len(rows)} vessel(s) matched:\n")
    for row in rows:
        data = row.asdict()
        vessel = clean(data.get("vessel"))
        name = clean(data.get("vesselName"))
        idents = clean(data.get("identifiers"))
        flag = clean(data.get("flag"))

        print(f"  • {vessel}" + (f"  ({name})" if name else ""))
        if idents:
            print(f"      identifiers: {idents}")
        if flag:
            print(f"      flag:        {flag}")

        # print any remaining (query-specific) fields, like times
        skip = {"vessel", "vesselName", "identifiers", "flag"}
        extras = {k: clean(v) for k, v in data.items() if k not in skip}
        for k, v in extras.items():
            print(f"      {k}: {v}")
        print()

print("=" * 70)
print("COMPETENCY QUESTION TESTS COMPLETE")
print("=" * 70)
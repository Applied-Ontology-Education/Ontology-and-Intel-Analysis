"""
Download BFO 2020 core and the Common Core Ontologies (CCO) modules into ../imports/
so that `python scripts/validate.py --with-cco` can check DRV against the full upper
and mid-level ontologies. imports/ is git-ignored (third-party files, re-downloadable).
"""
from pathlib import Path
from urllib.request import urlopen

DEST = Path(__file__).resolve().parent.parent / "imports"
CCO = "https://raw.githubusercontent.com/CommonCoreOntology/CommonCoreOntologies/develop/src/cco-modules/"
FILES = {
    "bfo-core.ttl": "http://purl.obolibrary.org/obo/bfo/2020/bfo-core.ttl",
    **{f"cco-{m}.ttl": CCO + f"{m}.ttl" for m in [
        "AgentOntology", "ArtifactOntology", "CurrencyUnitOntology", "EventOntology",
        "ExtendedRelationOntology", "FacilityOntology", "GeospatialOntology",
        "InformationEntityOntology", "QualityOntology", "TimeOntology", "UnitsOfMeasureOntology"]},
}

DEST.mkdir(exist_ok=True)
for name, url in FILES.items():
    data = urlopen(url, timeout=60).read()
    (DEST / name).write_bytes(data)
    print(f"{name:40s} {len(data):>9,d} bytes")

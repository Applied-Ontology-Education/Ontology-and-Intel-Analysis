"""
Draw the DRV diagrams used in the README and the presentation slides.

    python scripts/draw_diagrams.py

Writes PNGs to docs/diagrams/. Pure matplotlib, so no Graphviz install is needed.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "docs" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)

REUSED = ("#E8E8E8", "#555555")   # BFO / CCO
DRV = ("#DCEBFA", "#1F5FA8")      # DRV primitive
DEFINED = ("#FDE7CF", "#B35C00")  # DRV defined (reasoner-classified)
VALUE = ("#E6F4E6", "#2E7D32")    # value partitions


def box(ax, x, y, text, style, w=2.9, h=0.9, fs=9.5):
    fill, edge = style
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc=fill, ec=edge, lw=1.6))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="#111", wrap=True)
    return (x, y, w, h)


def edge_point(b, tx, ty):
    """Point on the border of box b in the direction of (tx, ty)."""
    x, y, w, h = b
    dx, dy = tx - x, ty - y
    if dx == 0 and dy == 0:
        return x, y
    sx = (w / 2 + 0.05) / abs(dx) if dx else 1e9
    sy = (h / 2 + 0.05) / abs(dy) if dy else 1e9
    s = min(sx, sy)
    return x + dx * s, y + dy * s


def arrow(ax, a, b, label, color="#333", rad=0.0, lpos=0.5, dy=0.17, fs=8.3, style="-|>", ls="-", dx=0.0):
    x1, y1 = edge_point(a, b[0], b[1])
    x2, y2 = edge_point(b, a[0], a[1])
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=1.3, ls=ls,
                                connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))
    mx, my = x1 + (x2 - x1) * lpos, y1 + (y2 - y1) * lpos
    ax.text(mx + dx, my + dy, label, ha="center", va="bottom", fontsize=fs, color=color, style="italic",
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.5))


def pattern_diagram():
    fig, ax = plt.subplots(figsize=(16.5, 10.2), dpi=150)
    ax.set_xlim(0, 20.5)
    ax.set_ylim(0, 13.0)
    ax.axis("off")
    ax.text(10.25, 12.6, "DRV core pattern (v1.1): symmetric veracity & sincerity assessments, BFO disposition intentions",
            ha="center", fontsize=13.5, weight="bold")

    agent = box(ax, 2.3, 8.3, "Person (CCO)\n[Organization may be target]", REUSED, w=3.3, fs=9.0)
    intent = box(ax, 2.3, 4.6, "Deceptive Intention\n(BFO:disposition · Person only)\nto deceive | to conceal", DRV, w=3.6, h=1.05, fs=8.7)
    assertion = box(ax, 7.8, 8.3, "Assertion\n(CCO Act of Representative\nCommunication)", REUSED, w=3.2, h=1.15)
    display = box(ax, 7.8, 4.6, "Display Act\n(decoy, camouflage)", DRV, w=3.0)
    sinc_assess = box(ax, 7.8, 10.6, "Sincerity Assessment\n(symmetric AnalyticAssessment)", DRV, w=3.7, fs=8.7)
    sinc_val = box(ax, 2.3, 10.6, "Sincerity Value\nsincere | insincere | undetermined", VALUE, w=3.9, fs=8.4)
    claim = box(ax, 12.9, 8.3, "Claim\n(CCO descriptive ICE)", DRV, w=2.9)
    report = box(ax, 12.9, 10.6, "Intelligence Report\n(CCO Report)", DRV, w=2.9)
    assess = box(ax, 18.0, 8.3, "Veracity Assessment\n(AnalyticAssessment)", DRV, w=3.2, fs=9.0)
    vval = box(ax, 18.0, 10.6, "Veracity Value\naccurate | inaccurate | undetermined", VALUE, w=4.3, fs=8.4)
    conf = box(ax, 18.0, 6.2, "Confidence Level\nhigh | moderate | low", VALUE, w=3.2)
    concl = box(ax, 12.9, 4.6, "Analytic Conclusion\n(is a Claim)", DRV, w=2.9)
    analysis = box(ax, 18.0, 4.0, "Intelligence Analysis Act\n(CCO Act of Info. Processing)", DRV, w=3.5, h=1.0)

    arrow(ax, assertion, agent, "has agent")
    arrow(ax, intent, agent, "inheres in\n(Person only)", rad=0.25, lpos=0.5, dx=0.95, fs=8.0)
    arrow(ax, intent, agent, "is directed at", rad=-0.25, lpos=0.5, color="#7a3fa0", dx=-1.05)
    arrow(ax, assertion, intent, "realizes", lpos=0.48)
    arrow(ax, display, intent, "realizes")
    arrow(ax, sinc_assess, assertion, "assesses sincerity of", dy=0.05)
    arrow(ax, sinc_assess, sinc_val, "has sincerity value")
    arrow(ax, assertion, claim, "communicates claim")
    arrow(ax, claim, display, "is induced by", lpos=0.5, color="#a33")
    arrow(ax, report, claim, "contains claim", dy=0.05)
    arrow(ax, assess, claim, "assesses (functional)")
    arrow(ax, assess, vval, "has veracity value", dy=0.05)
    arrow(ax, assess, conf, "has confidence", dy=0.05)
    arrow(ax, concl, claim, "based on evidence\n(transitive ancestor)", color="#1F5FA8")
    arrow(ax, analysis, concl, "produces conclusion")

    defined = [
        "Lie  ≡  AssertionAssessedInsincere ⊓ ∃realizes.DeceptiveIntention      (Lackey LIE-L, assessment layer)",
        "Palter  ≡  AssertionAssessedSincere ⊓ ∃realizes.DeceptiveIntention",
        "SincereInaccurateAssertion  ≡  AssertionAssessedSincere ⊓ ∃communicatesClaim.ClaimAssessedInaccurate  (non-deceptive via SPARQL CQ5)",
        "DeceptiveAct  ≡  Act ⊓ ∃realizes.DeceptiveIntention          DeceptiveDisplay  ≡  DisplayAct ⊓ ∃realizes.DeceptiveIntention",
        "ClaimAssessedInaccurate  ≡  Claim ⊓ ∃isAssessedBy.(VeracityAssessment ⊓ value=inaccurate)   [ContestedClaim / ContestedSincerity allowed]",
        "IncorrectReport  ≡  IntelligenceReport ⊓ ∃containsClaim.ClaimAssessedInaccurate",
        "MistakenConclusion  ≡  AnalyticConclusion ⊓ ClaimAssessedInaccurate",
        "DeceptionInducedError  ≡  MistakenConclusion ⊓ ∃hasEvidentialAncestor.(∃isInfluencedBy.DeceptiveAct)",
    ]
    ax.add_patch(FancyBboxPatch((0.4, 0.25), 19.7, 2.85, boxstyle="round,pad=0.05", fc=DEFINED[0], ec=DEFINED[1], lw=1.6))
    ax.text(0.7, 2.85, "Defined classes (HermiT infers these; SHACL enforces mandatory min 1 / max 1 assessment links):", fontsize=9.8, weight="bold", va="top", color=DEFINED[1])
    for i, d in enumerate(defined):
        ax.text(0.85, 2.46 - i * 0.28, d, fontsize=8.4, va="top", family="DejaVu Sans")

    for i, (lbl, st) in enumerate([("reused BFO / CCO", REUSED), ("DRV class", DRV), ("value partition", VALUE), ("defined class", DEFINED)]):
        ax.add_patch(FancyBboxPatch((3.6 + i * 3.4, 11.75), 0.4, 0.3, boxstyle="round,pad=0.02", fc=st[0], ec=st[1]))
        ax.text(4.15 + i * 3.4, 11.9, lbl, fontsize=9, va="center")
    fig.savefig(OUT / "drv-pattern.png", bbox_inches="tight")
    plt.close(fig)


def distinctions_grid():
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=150)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.6)
    ax.axis("off")
    ax.text(6, 6.3, "Truth value is not enough: assessed sincerity and intention do the work", ha="center", fontsize=14.5, weight="bold")
    ax.text(5.0, 5.55, "realizes a deceptive intention", ha="center", fontsize=11, weight="bold")
    ax.text(9.4, 5.55, "no deceptive intention (checked in SPARQL)", ha="center", fontsize=10.5, weight="bold")
    ax.text(1.3, 4.35, "ASSESSED\nINSINCERE", ha="center", va="center", fontsize=11, weight="bold")
    ax.text(1.3, 2.75, "ASSESSED\nSINCERE", ha="center", va="center", fontsize=11, weight="bold")
    ax.text(1.3, 1.15, "NO assertion\n(display act)", ha="center", va="center", fontsize=11, weight="bold")
    cells = [
        (5.0, 4.35, "LIE\n(deceitful or concealing)\nclaim may be TRUE or FALSE", DEFINED),
        (9.4, 4.35, "assessed insincere, no deceptive aim\nnot a lie under LIE-L\n(rare; left unclassified)", REUSED),
        (5.0, 2.75, "PALTER\nsincere words used to mislead\n(if inaccurate: SincereInaccurateAssertion)", DEFINED),
        (9.4, 2.75, "non-deceptive sincere assertion\nif inaccurate + no deception (CQ5):\nHONEST MISREPORT", VALUE),
        (5.0, 1.15, "DECEPTIVE DISPLAY\n(decoys: nothing is said)", DEFINED),
        (9.4, 1.15, "ordinary activity", REUSED),
    ]
    for x, y, t, st in cells:
        box(ax, x, y, t, st, w=4.15, h=1.4, fs=10.0)
    ax.text(6, 0.1, "Every orange cell is a drv:DeceptiveAct. A false claim (drv:ClaimAssessedInaccurate) can occur in any row.",
            ha="center", fontsize=9.5, style="italic")
    fig.savefig(OUT / "drv-distinctions.png", bbox_inches="tight")
    plt.close(fig)


def evolution_diagram():
    """v0.1 (Presentation 1) vs v1.1 (Presentation 2 / final)."""
    fig, ax = plt.subplots(figsize=(13.2, 5.6), dpi=150)
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 5.8)
    ax.axis("off")
    ax.text(3.15, 5.4, "v0.1 (Presentation 1)", ha="center", fontsize=13, weight="bold")
    ax.text(9.8, 5.4, "v1.1 (Presentation 2 / Final)", ha="center", fontsize=13, weight="bold")
    left = [
        "FalseStatement: a built-in property of a claim",
        "Lie ≡ Assertion ⊓ ∃communicates.FalseStatement\n⊓ ∃realizes.IntentionToDeceive  (LIE-T)",
        "Deception = communication only;\nIntention under realizable entity",
        "Conclusion simply 'wrong' or 'right';\nno SHACL completeness checks",
    ]
    right = [
        "Veracity & Sincerity = symmetric ASSESSMENTS\n(disagreement allowed; SHACL enforces min/max 1)",
        "Lie ≡ AssertionAssessedInsincere\n⊓ ∃realizes.DeceptiveIntention  (LIE-L)",
        "DisplayAct for decoys; Intention ⊑ BFO:disposition\ninhering in Person only (never Organization)",
        "Transitive evidential ancestry + OWA-safe SPARQL\nfor non-deceptive honest misreports (CQ5) & errors (CQ7)",
    ]
    for i, (l, r) in enumerate(zip(left, right)):
        y = 4.4 - i * 1.12
        box(ax, 3.15, y, l, REUSED, w=5.7, h=0.88, fs=9.2)
        box(ax, 9.8, y, r, DRV, w=6.4, h=0.88, fs=9.0)
        ax.annotate("", xy=(6.55, y), xytext=(6.05, y), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#B35C00"))
    fig.savefig(OUT / "drv-evolution.png", bbox_inches="tight")
    plt.close(fig)


def v01_diagram():
    """The first, simpler version of the pattern shown in Presentation 1."""
    fig, ax = plt.subplots(figsize=(14.5, 6.4), dpi=150)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.text(9, 7.6, "DRV v0.1: first version of the pattern (Presentation 1)", ha="center", fontsize=14, weight="bold")
    src = box(ax, 2.3, 5.6, "Source\n(Person / Organization)", REUSED)
    asr = box(ax, 7.0, 5.6, "Assertion\n(CCO Act of Representative\nCommunication)", REUSED, w=3.3, h=1.15)
    stmt = box(ax, 12.0, 5.6, "Statement\n(CCO descriptive ICE)", DRV)
    intent = box(ax, 7.0, 2.9, "Intention to Deceive", DRV)
    rpt = box(ax, 12.0, 7.0 - 0.15, "Intelligence Report", DRV, h=0.7)
    concl = box(ax, 12.0, 2.9, "Analytic Conclusion", DRV)
    fs = box(ax, 15.7, 4.25, "FalseStatement\n(statement that is false)", DEFINED)
    arrow(ax, asr, src, "has agent")
    arrow(ax, asr, stmt, "communicates")
    arrow(ax, rpt, stmt, "contains", dy=0.05)
    arrow(ax, asr, intent, "realizes")
    arrow(ax, concl, stmt, "based on")
    arrow(ax, fs, stmt, "subclass of", ls="--", color="#B35C00", dy=0.12)
    ax.add_patch(FancyBboxPatch((0.4, 0.2), 17.2, 1.35, boxstyle="round,pad=0.05", fc=DEFINED[0], ec=DEFINED[1], lw=1.4))
    ax.text(0.7, 1.3, "Defined classes in v0.1:", fontsize=10, weight="bold", va="top", color=DEFINED[1])
    ax.text(0.9, 0.95, "Lie  ≡  Assertion ⊓ ∃communicates.FalseStatement ⊓ ∃realizes.IntentionToDeceive      (traditional LIE-T)", fontsize=9.5, va="top")
    ax.text(0.9, 0.62, "IncorrectReport  ≡  Report ⊓ ∃contains.FalseStatement           MistakenConclusion  ≡  Conclusion ⊓ FalseStatement", fontsize=9.5, va="top")
    fig.savefig(OUT / "drv-v01-pattern.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    v01_diagram()
    pattern_diagram()
    distinctions_grid()
    evolution_diagram()
    for p in sorted(OUT.glob("*.png")):
        print(p.name)

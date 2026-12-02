"""Example 4 — Coxeter and Artin diagrams of the abstract group.

    uv run python example_diagrams.py

A diagram is a pure function of the Coxeter matrix: nodes are the generators,
edges carry the orders m_ij. It needs no geometric realization at all — which
is why it draws groups that `cx.figure` REFUSES (see part 3).

The two conventions are complementary; each omits what the other draws:

    pair     coxeter                 artin
    m = 2    no edge                 edge labeled 2
    m = 3    unlabeled edge          edge labeled 3
    m >= 4   edge labeled m          edge labeled m
    m = inf  dashed edge             no edge

Writes six SVGs and two PNGs into outputs/.
"""

from pathlib import Path

import coxeter_groups as cx

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

# ── 1. the same group, both conventions ───────────────────────────────────
# The (2,3,7) triangle group, by its polygon presentation: m(0,1)=2,
# m(1,2)=3, m(2,0)=7. Every order is finite, so both conventions draw all
# three walls' relations -- but coxeter drops the right angle (m=2) and leaves
# m=3 unlabeled, while artin spells every one of them out.
for style in ("coxeter", "artin"):
    cx.diagram([2, 3, 7], style=style).save(OUT / f"diagram-237-{style}.svg")

# ── 2. complementary: the pentagon and the pentagram ──────────────────────
# The right-angled pentagon: five walls, each perpendicular to its two
# neighbors (m=2), and non-adjacent walls that never meet (m=infinity).
#
#   artin   -> the PENTAGON  (the five adjacent pairs, labeled 2)
#   coxeter -> the PENTAGRAM (the five infinite pairs, dashed)
#
# Same group, two readings. The picture is the clearest way to feel why both
# conventions are worth having: for right-angled groups the Coxeter diagram
# would be EMPTY if infinity were not drawn.
for style in ("coxeter", "artin"):
    cx.diagram([2, 2, 2, 2, 2], style=style).save(OUT / f"diagram-pentagon-{style}.svg")

# ── 3. groups with no 2D picture still have a diagram ─────────────────────
# Rank 4, every order finite: the chamber is a 3-dimensional simplex, so the
# 2D pipeline refuses it. The diagram does not care -- it never realizes
# anything.
B4 = [
    [1, 4, 2, 2],
    [4, 1, 3, 2],
    [2, 3, 1, 3],
    [2, 2, 3, 1],
]

try:
    cx.figure(B4).tessellation(ball=3.0).check()
except cx.CoxeterVizError as e:
    print("cx.figure refuses B4:")
    print("   ", e.problems[0]["problem"][:90], "...")

cx.diagram(B4, style="artin").save(OUT / "diagram-b4-artin.svg")
cx.diagram(B4, style="artin").save(OUT / "diagram-b4-artin.png", scale=3, background="white")
print("cx.diagram draws it anyway -> diagram-b4-artin.svg")

# A free product: two generators with NO relation between them (m = infinity,
# the -1 sentinel). No compact chamber exists, so again there is no tiling --
# but the diagram is one dashed edge.
cx.diagram([[1, -1], [-1, 1]], style="coxeter").save(OUT / "diagram-free-product.svg")
cx.diagram([[1, -1], [-1, 1]], style="coxeter").save(OUT / "diagram-free-product.png", scale=3, background="white")

print("wrote 6 SVGs and 2 PNGs to", OUT)

"""Example 5 — one selection, three pictures: highlighting a parabolic.

    uv run python example_highlight.py

A SELECTION is a subset S of the generators, and the object it names is the
standard parabolic subgroup W_S = <s_i : i in S>.  `g.parabolic(S)` builds it.
The same selection means something in every picture:

    S               diagram                 tiling                  Cayley graph
    {i}             node i                  the chamber + mirror    the i-edges
    {i,j} meeting   the edge i-j            the 2m-gon cell         the 2m-cycles
    general S       the induced subgraph    the W_S-orbit           the W_S subgraph

Because the selection carries its own color, passing it to all three makes the
pictures agree by construction -- put them side by side and the same data is
the same color in each.

Writes one PNG per picture, per selection, into outputs/.
"""

from pathlib import Path

import coxeter_groups as cx

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

# The (2,3,7) triangle group. Generator indexing is load-bearing and shared by
# EVERYTHING -- words, walls, diagram nodes, Cayley edge labels -- so S is just
# a list of indices.  m(0,1)=2, m(1,2)=3, m(2,0)=7.
g = cx.CoxeterGroup.from_polygon([2, 3, 7])

# ── the compute side: a parabolic is a real mathematical object ───────────
# W_S is itself a Coxeter group (its matrix is the principal submatrix), and it
# is FINITE exactly when the selected walls meet -- which is exactly when there
# is a cell to draw.
for S in ([0, 1], [1, 2], [0, 2], [0, 1, 2]):
    p = g.parabolic(S)
    order = p.order() if p.is_finite() else "infinite"
    print(f"  W_{S}: matrix {p.coxeter_matrix}  finite={p.is_finite()}  |W_S|={order}")

# ── one selection, drawn three ways ───────────────────────────────────────
# S = {1,2}: walls 1 and 2 meet at angle pi/3, so W_S is the dihedral group of
# order 6 and its cell is the hexagon of 6 chambers around that vertex.
sel = g.parabolic([1, 2], color="#e84a5f")
print(f"\nhighlighting W_{list(sel.generators)}, order {sel.order()}")

cx.diagram(g, style="artin", highlight=sel).save(OUT / "highlight-diagram.png", scale=3, background="white")

(
    cx.figure(g, model="poincare", title="(2,3,7) with the W_{1,2} cell")
    .tessellation(ball=3.5, color="parity", highlight=sel)
    .walls(width=0.04)
    .save(OUT / "highlight-tiling.png", scale=3, background="white")
)

(
    cx.figure(g, model="poincare")
    .tessellation(ball=3.5, color="parity", opacity=0.3)
    .cayley(ball=3.5, highlight=sel)
    .save(OUT / "highlight-cayley.png", scale=3, background="white")
)

# ── a second selection, for contrast ──────────────────────────────────────
# S = {0,2}: order 7, so a 14-chamber cell -- and a different color, so the two
# selections stay distinguishable when you put the pictures side by side.
other = g.parabolic([0, 2], color="#2f6fb7")
cx.diagram(g, style="artin", highlight=other).save(OUT / "highlight2-diagram.png", scale=3, background="white")
(
    cx.figure(g, model="poincare")
    .tessellation(ball=3.5, color="parity", highlight=other)
    .walls(width=0.04)
    .save(OUT / "highlight2-tiling.png", scale=3, background="white")
)

# ── walls that never meet bound no cell, and the engine says so ───────────
# In the right-angled pentagon, walls 0 and 2 are non-adjacent: they never
# meet, W_S is infinite, and there is nothing to highlight. The diagram can
# still show the selection (it needs no geometry); the tiling refuses.
pent = cx.CoxeterGroup.from_polygon([2, 2, 2, 2, 2])
infinite = pent.parabolic([0, 2])
print(f"\npentagon W_{list(infinite.generators)}: finite={infinite.is_finite()}")

cx.diagram(pent, style="coxeter", highlight=infinite).save(
    OUT / "highlight-infinite-diagram.png", scale=3, background="white"
)
try:
    cx.figure(pent).tessellation(ball=2.5, highlight=infinite).check()
except cx.CoxeterVizError as e:
    print("   the tiling refuses:", e.problems[0]["problem"][:95], "...")

print("\nwrote 6 PNGs to", OUT)

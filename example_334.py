"""Example 1 — the (3,3,4) triangle group: a bag of words and its inverses.

    uv run python example_334.py

Draws the bag and its inverses over the tiling, producing two PNGs
(334-bag.png, 334-inverses.png) and one HTML (334.html) that toggles
between them.
"""

from pathlib import Path

import coxeter_groups as cx

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

# The (3,3,4) triangle group, by its fundamental polygon — the cyclic list of
# vertex orders: m(0,1)=3, m(1,2)=4, m(2,0)=3  ->  [3, 4, 3].
g = cx.CoxeterGroup.from_polygon([3, 4, 3])
assert g.coxeter_matrix == [[1, 3, 3], [3, 1, 4], [3, 4, 1]]  # 01=3, 02=3, 12=4

# A bag of words (deduped by the element each names).
ws = g.words([
    [],
    [0],
    [0, 1],
    [0, 1, 0],
    [1, 0],
    [1],
    [1, 2],
    [1, 2, 1],
    [1, 2, 1, 2],
    [1, 2, 1],
    [2, 1],
    [2],
    [2, 0],
    [2, 0, 1],
    [2, 1, 0],
    [2, 1, 0, 1],
    [0, 2],
    [0, 2, 0],
    [0, 2, 0, 1],
    [0, 2, 0, 1, 0],
    [0, 2, 1, 0],
    [0, 2, 1],
    [0, 1, 2],
    [0, 1, 2, 0],
    [0, 1, 0, 2, 0],
    [0, 1, 0, 2],
    [0, 1, 0, 2, 1],
    [0, 1, 0, 2, 1, 0],
    [1, 0, 2],
    [1, 0, 2, 0],
    [1, 2, 0],
    [1, 2, 1, 0],
    [1, 2, 1, 0, 2],
    [1, 2, 1, 0, 2, 0],
    [2, 1, 2, 1, 0],
    [1, 2, 1, 2, 0, 1],
    [2, 1, 2, 0, 1],
    [2, 1, 2, 0],
])
print(f"{len(ws)} distinct elements in the word set")

# One figure, two views over the same tiling: the set, and its inverses.
# tiles() takes the WordSet directly.
fig = (
    cx.figure(g, model="poincare", title="(3,3,4): a word set and its inverses")
    .tessellation(color="parity")
    .view("words").tiles(ws, fill="#d15954")
    .view("inverses").tiles(ws.invert(), fill="#2f6fb7")
    .figure
)

pngs = fig.save(OUT / "334.png", scale=3)  # per view -> 334-words.png, 334-inverses.png
html = fig.save(OUT / "334.html")          # the toggle page
print("wrote", [p.name for p in pngs], "and", html.name)

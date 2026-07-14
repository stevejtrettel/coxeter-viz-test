"""Example 3 — the interactive group explorer: the GROUP left unspecified.

    uv run python example_explorer.py

Instead of drawing one fixed group, we leave the group *unspecified* — a live
input — and let the saved page redraw as you type. ``cx.unspecified`` marks a
field open; dropped into ``cx.polygon`` it opens the polygon's vertex-order
sequence, with ``[2, 3, 7]`` as the starting value. Everything else (the
tessellation, the walls) is ordinary and shared by every value the input takes.

Opening ``explorer.html`` shows a text box (top-left) prefilled ``2, 3, 7`` —
the (2,3,7) hyperbolic triangle tiling. Type a new comma-separated sequence and
the tiling recomputes:

    2, 3, 7        the (2,3,7) triangle group           (hyperbolic)
    2, 4, 4        the (2,4,4) triangle group           (Euclidean)
    2, 3, 5        the (2,3,5) triangle group           (spherical)
    2, 2, 2, 2, 2  the right-angled pentagon            (hyperbolic)
    2, 3, 2, 6     a right-angled-cornered quadrilateral (hyperbolic)

A refused sequence (too few walls, or a non-2D combination) shows the engine's
reason in the page, never a crash. Pan/zoom and the SVG/PNG corner export the
value currently on screen, exactly as for a fixed figure.
"""

from pathlib import Path

import coxeter_groups as cx

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

# The group is a polygon whose vertex-order sequence is left OPEN, defaulting to
# [2, 3, 7]. The layers below are the ordinary layers — the same drawing for
# whatever sequence the input holds.
fig = cx.polygon(cx.unspecified([2,3,2,3]), title="group explorer")
fig.tessellation(color="parity")
fig.walls(width=0.04)

out = fig.save(OUT / "explorer.html")
print(f"wrote {out} — open it and edit the polygon field (try 2,2,2,2,2)")

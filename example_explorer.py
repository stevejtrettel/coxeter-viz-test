"""Example 3 — the interactive group explorer: fields left as VARIABLES.

    uv run python example_explorer.py

Instead of drawing one fixed figure, we leave fields *variable* — live inputs —
and let the saved page redraw as you type. ``cx.variable`` marks a field open;
dropped into ``cx.polygon`` it opens the polygon's vertex-order sequence, and
passed as ``cayley(depth=...)`` it opens the Cayley graph's word-length depth.
Everything else is ordinary and shared by every value the inputs take.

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


# set up the ability to save to "outputs"
from pathlib import Path
OUT = Path("outputs")

# our cox group package
import coxeter_groups as cx



# create a polygon with variable angle data
# this variable field is a live input in the html, defaulting to 2,3,2,3
fig = cx.polygon(cx.variable([2,3,2,3]), title="group explorer")
fig.tessellation(color="parity")
# the Cayley graph's depth is variable too — a second live input (default 8).
# the graph is CPU-enumerated (not the GPU fill), so depth visibly grows it.
fig.cayley(depth=cx.variable(8))
fig.walls(width=0.04)

out = fig.save(OUT / "explorer.html")
print(f"wrote {out} — open it and edit the polygon field (try 2,2,2,2,2)")

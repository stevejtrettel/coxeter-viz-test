import coxeter_viz as cx

# --- pick a triangle group: swap in exactly one fig = ... block ---

# (2,3,5) icosahedral — spherical: 1/2+1/3+1/5 > 1, only 120 triangles
# fig = cx.figure([[1, 2, 5],
#                  [2, 1, 3],
#                  [5, 3, 1]], title="the (2,3,5) icosahedral tiling")

# (2,3,6) — Euclidean: 1/2+1/3+1/6 = 1 exactly, the flat plane
# fig = cx.figure([[1, 2, 6],
#                  [2, 1, 3],
#                  [6, 3, 1]], title="the (2,3,6) Euclidean tiling")

# (2,3,7) — the smallest hyperbolic triangle group (Hurwitz)
fig = cx.figure([[1, 2, 7],
                 [2, 1, 3],
                 [7, 3, 1]], title="the (2,3,7) tiling")

# (2,4,5) — hyperbolic, right angle + π/4 + π/5
# fig = cx.figure([[1, 2, 5],
#                  [2, 1, 4],
#                  [5, 4, 1]], title="the (2,4,5) tiling")

# (3,3,4) — hyperbolic with no right angle
# fig = cx.figure([[1, 3, 4],
#                  [3, 1, 3],
#                  [4, 3, 1]], title="the (3,3,4) tiling")

# (5,5,5) — equilateral hyperbolic triangle, all angles π/5
# fig = cx.figure([[1, 5, 5],
#                  [5, 1, 5],
#                  [5, 5, 1]], title="the (5,5,5) tiling")
fig.tessellation(ball=4.0, color="parity")
fig.walls(width=0.05)

fig.save("237.html")            # self-contained live page: pan, zoom
fig.save("237.png", scale=4)    # GPU shader render at 4×
fig.save("237.svg")             # exact vector picture
fig.check()                     # raises CoxeterVizError on a refusal

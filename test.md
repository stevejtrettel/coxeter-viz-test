# coxeter-viz-test — a consumer repo for `coxeter-groups`

A second repo that *uses* the package the way a stranger would — the real
test of the product seam. Plain Python; never touches TypeScript/node/npm.

## Install (editable, day-to-day)

`pyproject.toml` depends on `coxeter-groups[export]`, sourced from the
coxeter-viz repo **root** (the package moved there from `python/` when it
went src-layout):

```toml
[tool.uv.sources]
coxeter-groups = { path = "../coxeter-viz", editable = true }
```

```bash
uv sync                              # resolve + install
uv run playwright install chromium   # once, for PNG/SVG (HTML needs no browser)
```

A `make bundle` in the coxeter-viz repo flows into the consumer instantly —
the engine is the two committed files in `src/coxeter_groups/viz/_static/`.

## Wheel mode (dress rehearsal for PyPI)

Catches packaging bugs (e.g. `_static/` missing from the wheel):

```bash
cd ../coxeter-viz && uv build        # → dist/coxeter_groups-0.1.0-*.whl
cd ../coxeter-viz-test
uv remove coxeter-groups
uv add ../coxeter-viz/dist/coxeter_groups-0.1.0-py3-none-any.whl
```

## Run the examples

```bash
uv run python first.py               # a triangle group → html/png/svg + check()
uv run python compute_and_views.py   # from_polygon, bags, set-ops, views
```

## What to verify

- `237.html` / `two_bags.html` open from the filesystem with no network and
  pan/zoom; `two_bags.html`'s control swaps views at a fixed camera.
- The PNG is a genuine shader render at `scale×` (not upscaled); the SVG is
  vector all the way down.
- Refusals surface as values: `cx.figure([[1, -1], [-1, 1]]).check()` raises
  `CoxeterVizError` naming the reason, not a crash.
- Wheel mode works with the coxeter-viz repo renamed/absent — proof the
  wheel is self-contained.

## The package

`import coxeter_groups as cx`

- **Compute**: `cx.CoxeterGroup(matrix)` / `.from_polygon([2,3,7])`;
  `Element` (words, hashable); `Bag` (`g.ball`/`g.sphere`, `.invert`/`.shift`,
  `|`/`&`/`-`, `.words()`).
- **Viz**: `cx.figure(matrix_or_group)` / `cx.polygon(orders)`; ops
  (`tessellation`, `tiles`, `walls`, `cayley`, `hull`, `cosets`, `uniform`);
  `fig.view(name)` for a shared background + swappable views;
  `save('.html' | '.svg' | '.png')` (one file per view when there are views).

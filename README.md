# coxeter-viz-test

Runnable examples for the [`coxeter-groups`](../coxeter-viz) package. Each
example is a single self-contained script that writes its pictures into
`outputs/`.

The package is consumed here as an **editable local dependency** (see
`pyproject.toml`), so edits in `../coxeter-viz` take effect immediately — no
reinstall.

## Setup (once)

```sh
uv sync                      # creates .venv and installs coxeter-groups[export]
uv run playwright install chromium
```

`uv sync` is enough for `.html` output. The second line is only needed for
`.svg` / `.png`: those run the engine in headless Chromium, so they need a
browser. **Every example below writes SVG or PNG, so run both lines.**

> If you see `does not match the project environment path` warnings, another
> venv is active in your shell. It is only a warning — `uv run` uses this
> project's `.venv` regardless. Add `--active` to use the active one instead.

## Running an example

```sh
uv run python example_diagrams.py
```

Pictures land in `outputs/`. That directory is gitignored; delete it freely.

## The examples

| script | what it shows |
|---|---|
| `example_334.py` | A **word set and its inverses** over the (3,3,4) tiling. Builds a bag of words with `g.words([...])`, uses `WordSet` algebra (`.invert()`), and draws two **views** over one background — producing two PNGs and one HTML page that toggles between them. |
| `example_explorer.py` | The **live group explorer**: a `.html` page with an input box for the group, redrawing the tiling as you type. |
| `example_diagrams.py` | **Coxeter and Artin diagrams** — the abstract group drawn as a graph. Both conventions on one group; the right-angled pentagon drawn as a pentagon (artin) and a pentagram (coxeter); and two groups that have *no 2D picture at all* but still have diagrams. |
| `example_highlight.py` | **Selections**: `g.parabolic(S)` as a first-class object, highlighted in the diagram, the tiling, and the Cayley graph — the same selection, the same color, three pictures. Also shows a selection whose walls never meet, which the tiling correctly refuses. |

Run them all:

```sh
for f in example_*.py; do uv run python "$f"; done
```

## What to look at first

If you only run one thing, run

```sh
uv run python example_highlight.py
```

and open `outputs/highlight-diagram.png`, `outputs/highlight-tiling.png` and
`outputs/highlight-cayley.png` **side by side**. They are three pictures of one
mathematical object: the parabolic subgroup W_{1,2} of the (2,3,7) triangle
group. The library does not compose them for you — put them beside each other
in whatever you are writing.

## Conventions worth knowing

- **Generator indexing is load-bearing** and identical everywhere: a word is a
  list of generator indices, `polygon([2,3,7])` puts wall *k* at index *k*, a
  diagram node *is* a generator, and a Cayley edge is labeled by one. A
  selection is therefore just a list of indices.
- **The polygon presentation is the default 2D input**: `[m₀,…,m_{n−1}]` is a
  cyclic list of *vertex* orders, entry *k* = the order of `s_k·s_{k+1 mod n}`.
  So `[2,3,7]` is the (2,3,7) triangle group and `[2,2,2,2,2]` is the
  right-angled pentagon.
- **The geometry is inferred, never declared.** You give the abstract group;
  the engine decides spherical / Euclidean / hyperbolic and realizes it.
- **Refusals are values, not crashes.** A group with no 2D picture raises
  `cx.CoxeterVizError` carrying the mathematical reason in `.problems`. Both
  new examples deliberately trigger one and print it.
- **Diagrams need no realization**, so `cx.diagram` works for groups
  `cx.figure` refuses — rank ≥ 4, free products, non-compact chambers.
- **PNG backgrounds are transparent by default** — deliberately, so an
  exported disk composites cleanly onto anything. That reads as *clear*, not
  white, in most viewers, which can make a light picture (a Cayley graph over a
  faded tiling) hard to see. Pass `background="white"` to `save()` when you
  just want to look at it; every PNG in these examples does. SVG is unaffected.
- **Diagrams have no `.html` yet** (they have no camera to pan or zoom);
  `save('.svg')` and `save('.png')` both work.

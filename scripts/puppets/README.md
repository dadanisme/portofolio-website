# Puppets

Python code that draws and carves the shadow puppets of this website, and the batik cloth.

## Run

    python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt
    .venv/bin/python build.py guru celeng     # some sheets, written to out/
    .venv/bin/python build.py                 # everything, takes a few minutes
    .venv/bin/python build.py --publish guru  # overwrite public/puppets and the atlas

After `--publish`, format `atlas.json` with Prettier as the rest of the repo is.

The `nama` sheet (letters) needs Inknut Antiqua Black (OFL). Download it from Google Fonts and pass
`--font path/to/InknutAntiqua-Black.ttf`, or save it under that name in `fonts/`.

## How a figure is described

Units: a standing figure is about 1000 tall, y grows downward, feet at y = 0, facing right.

A puppet is a list of leather regions from back to front; later regions cover earlier ones.

    g = blob([(0, -200), (60, -100), (0, 0), (-60, -100)])   # shape through control points
    R(g, "red", contour(g, 8, "tratasan") + pattern(g.buffer(-20), m_star(20)))

`R` takes a shape, a colour ramp and a list of holes. Shapes come from `blob`, `stroke`, `leaf`,
`curl` and `ellipse`; holes from `contour`, `pattern`, `along` and `slits`. Limbs that move are
separate parts drawn hanging down from a joint at (0, 0).

## Folders

- `kit/`, `figure.py`: curves, carving, painting and shared body parts.
- `cast/`, `crew/`, `battle/`, `product/`, `scene/`: the drawings.
- `sheets.py`: one entry per sheet with its scale. `export.py`: packs parts into mask and paint.

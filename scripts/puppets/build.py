"""Draw the puppet sheets: python build.py [ids...] [--out DIR | --publish] [--font FILE]"""
import argparse, io, json, sys, tempfile
from pathlib import Path
from PIL import Image
from export import export
from scene.batik import batik
from sheets import SHEETS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PUBLIC = ROOT / "public/puppets"
ATLAS = ROOT / "src/stage/puppets/atlas.json"
FONT = HERE / "fonts/InknutAntiqua-Black.ttf"

def smallest(src, mode, quality):
    """Re-encoding at web quality can come out larger than the master, so keep the smaller one."""
    b = io.BytesIO(); Image.open(src).convert(mode).save(b, "WEBP", quality=quality, method=6)
    return min((b.getvalue(), src.read_bytes()), key=len)

def draw(pid, out, font):
    parts, joints, options = SHEETS[pid](font)
    with tempfile.TemporaryDirectory() as tmp:
        d = export(tmp, pid, parts, joints, **options)
        for kind, mode, quality in (("mask", "L", 60), ("paint", "RGB", 64)):
            name = f"{pid}.{kind}.webp"
            (out / name).write_bytes(smallest(Path(tmp) / name, mode, quality))
    # The published atlas entry for satria lists its parts in packing order, tallest first.
    if pid == "satria": del d["order"]
    d["id"] = d.pop("id"); d.setdefault("order", list(d["parts"]))
    return d

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("ids", nargs="*", help="sheet ids, or batik; default is everything")
    where = ap.add_mutually_exclusive_group()
    where.add_argument("--out", type=Path, default=HERE / "out", help="output folder (default: out/)")
    where.add_argument("--publish", action="store_true", help="overwrite the files the site serves")
    ap.add_argument("--font", type=Path, default=FONT, help="Inknut Antiqua Black, needed for nama")
    a = ap.parse_args()
    ids = a.ids or [*SHEETS, "batik"]
    unknown = [i for i in ids if i not in SHEETS and i != "batik"]
    if unknown: sys.exit(f"unknown id: {' '.join(unknown)}\nknown: {' '.join(sorted(SHEETS))} batik")
    if "nama" in ids and not a.font.is_file():
        sys.exit(f"font not found: {a.font}\nSee README.md, or leave nama out.")
    out, atlas_file = (PUBLIC, ATLAS) if a.publish else (a.out, a.out / "atlas.json")
    out.mkdir(parents=True, exist_ok=True)
    atlas = json.loads(atlas_file.read_text()) if atlas_file.is_file() else {}
    for pid in ids:
        if pid == "batik": batik(out / "batik.webp")
        else: atlas[pid] = draw(pid, out, str(a.font))
        print(pid, flush=True)
    if atlas: atlas_file.write_text(json.dumps(dict(sorted(atlas.items())), separators=(",", ":")))

if __name__ == "__main__": main()

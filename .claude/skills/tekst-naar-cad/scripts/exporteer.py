#!/usr/bin/env python3
"""Voer een CadQuery-modelscript uit en exporteer het resultaat naar STEP, STL en een SVG-preview.

Het modelscript moet een variabele `resultaat` definiëren (een cq.Workplane of cq.Shape).

Gebruik: python exporteer.py <model.py> [<uitmap>]
"""
import os
import runpy
import sys

import cadquery as cq
from cadquery import exporters


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    model = sys.argv[1]
    uitmap = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(model))
    os.makedirs(uitmap, exist_ok=True)
    naam = os.path.splitext(os.path.basename(model))[0]

    ns = runpy.run_path(model)
    if "resultaat" not in ns:
        print("Fout: het modelscript definieert geen variabele 'resultaat'.")
        return 1
    obj = ns["resultaat"]
    vorm = obj.val() if isinstance(obj, cq.Workplane) else obj
    if not vorm.isValid():
        print("Waarschuwing: de vorm is geometrisch niet geldig; controleer het model.")

    bb = vorm.BoundingBox()
    paden = {ext: os.path.join(uitmap, f"{naam}.{ext}") for ext in ("step", "stl", "svg")}
    exporters.export(obj, paden["step"])
    exporters.export(obj, paden["stl"], tolerance=0.05, angularTolerance=0.1)
    # De SVG-exporter tekent Z naar beneden; draai alleen de preview 180 graden zodat ze rechtop staat.
    preview = cq.Workplane("XY").add(vorm).rotate((0, 0, 0), (1, 0, 0), 180)
    exporters.export(preview, paden["svg"], opt={"width": 600, "height": 450, "showAxes": False,
                                                   "projectionDir": (1.2, 1.6, -0.9), "showHidden": False})
    print(f"Afmetingen (mm): {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f}  |  volume: {vorm.Volume():.0f} mm3")
    for p in paden.values():
        print("->", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())

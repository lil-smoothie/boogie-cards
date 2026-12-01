---
name: tekst-naar-cad
description: Ontwerp 3D-onderdelen vanuit een beschrijving in tekst (houders, doosjes, beugels, tandwielen, behuizingen, reserveonderdelen) als parametrisch CadQuery-script en exporteer naar STEP (CAD) en STL (3D-printen) met een preview. Gebruik bij "maak een 3D-model", "iets om te 3D-printen", "CAD-bestand", "STL" of "STEP".
---

# Tekst naar CAD

Gebruikt CadQuery (open source, Apache-2.0) via pip. Niets anders van buitenaf.

## Installatie (eenmalig per sessie, ca. 1,7 GB)

```
python3 -m venv <scratchpad>/cadvenv
<scratchpad>/cadvenv/bin/pip install -q cadquery
```
Gebruik altijd de venv, nooit de systeem-Python. Op een volle schijf: eerst opruimen.

## Werkwijze

1. **Maten vastleggen.** Vraag de belangrijkste maten als ze ontbreken (één vraag, met een voorstel). Werk in mm. Noteer toleranties voor passingen: +0,2 tot 0,4 mm speling voor 3D-geprinte onderdelen die in elkaar moeten passen.
2. **Modelscript schrijven** (`<naam>.py`), parametrisch:
   - Alle maten als benoemde variabelen bovenaan, met commentaar.
   - Bouw uit eenvoudige vormen: `box`, `cylinder`, `extrude` van een schets, en combineer met `union` / `cut`.
   - Eindig met een variabele `resultaat`.
   - Start van `scripts/voorbeeld_gsmhouder.py`.
3. **Exporteren en controleren:**
   ```
   <scratchpad>/cadvenv/bin/python .claude/skills/tekst-naar-cad/scripts/exporteer.py <naam>.py <uitmap>
   ```
   Geeft afmetingen + volume, en schrijft `.step`, `.stl` en een `.svg`-preview.
   Render de SVG naar PNG met Playwright en bekijk ze zelf. Kloppen vorm, oriëntatie en afmetingen met de vraag?
4. **Printbaarheid** (als het geprint wordt): wanddikte minstens 1,2 mm, overhangen max. 45 graden of een plat vlak onderaan, gaten voor M3-schroeven 3,2 mm, geen zwevende delen.
5. **Opleveren:** STL en STEP met SendUserFile, plus de preview en de lijst met aanpasbare parameters.

## Valkuilen

- `fillet()` en `chamfer()` op randen na een `union` falen vaak (`StdFail_NotDone`). Rond af op de losse onderdelen vóór het samenvoegen, gebruik een kleinere straal, of laat het weg.
- Draaien met `rotate` gebeurt rond de oorsprong: plaats eerst, draai daarna, of draai rond een expliciet punt.
- Controleer met de afmetingen uit `exporteer.py` of het onderdeel niet per ongeluk 10x te groot of te klein is.

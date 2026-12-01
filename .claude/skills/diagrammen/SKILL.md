---
name: diagrammen
description: Maak strakke, redactionele diagrammen als HTML + inline SVG (flowchart, tijdlijn, proces, architectuur, vergelijking, cyclus, trechter, organigram, mindmap, matrix). Gebruik als iemand een schema, diagram, flow, overzichtstekening of infographic-structuur vraagt.
---

# Diagrammen

Resultaat: één zelfstandig `.html`-bestand met inline SVG. Geen externe libraries nodig.

## 1. Kies het juiste type

| Wat wil je tonen | Type |
|---|---|
| Stappen na elkaar | Proces (horizontaal) of flowchart (met beslissingen) |
| Iets wat terugkeert | Cyclus |
| Gebeurtenissen in de tijd | Tijdlijn |
| Van veel naar weinig | Trechter |
| Wie onder wie | Organigram / boom |
| Onderdelen die samenwerken | Architectuur (blokken + pijlen) |
| Twee assen, vier vakken | 2x2-matrix |
| Opties naast elkaar | Vergelijkingstabel |
| Ideeën rond één kern | Mindmap |
| Overlap | Venn |

Als een gewone lijst of tabel het even goed zegt: gebruik die en geen diagram.

## 2. Stijlregels

- Eén inktkleur voor lijnen en tekst, één accentkleur voor het ene belangrijkste element. Rest grijswaarden.
- Lijnen 1 tot 1.5px, geen schaduwen, geen gradients, geen 3D.
- Labels kort (max. 4 woorden per vak), in sentence case.
- Ruim: minstens 24px tussen vakken. Pijlen eindigen net vóór het vak.
- Lettertype: één serif voor de titel mag, labels in een rustige sans.
- Titel boven het diagram die de conclusie zegt ("Bestellingen blijven hangen bij betaling"), niet het onderwerp ("Bestelproces").
- Kleuren als CSS-variabelen met een dark-mode-variant; SVG gebruikt `currentColor` of `var(--...)`.

## 3. Bouwen

1. Schets de knopen en verbindingen eerst als lijst.
2. Reken posities uit op een grid (bv. kolommen van 200px, rijen van 120px) in plaats van op het oog.
3. Gebruik `viewBox` en `width="100%"` zodat het schaalt. Op smalle schermen: verticale variant of horizontaal scrollen binnen het diagram, nooit de pagina.
4. Voeg `<title>` en `aria-label` toe voor schermlezers.

## 4. Controleren

Render met Playwright, bekijk de screenshot: overlappen labels? lopen pijlen door vakken? leesbaar op 390px? Pas aan tot het klopt.

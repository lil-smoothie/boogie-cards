---
name: ig-profiel
description: Beoordeel een Instagram-profiel op 100 punten en geef concrete verbeteringen (bio, naam, profielfoto, highlights, grid, link). Gebruik bij /ig-profiel, "check mijn profiel", "score mijn Instagram", "betere bio".
argument-hint: <screenshot van je profiel of @handle + bio-tekst>
---

# /ig-profiel

Instagram kan niet automatisch uitgelezen worden. Vraag een **screenshot van het profiel** (bovenkant + eerste 9 posts). Geen screenshot: vraag bio, naam, aantal volgers en wat er in de highlights staat. Verzin niets over wat je niet ziet.

## Scorekaart (100)

| Onderdeel | Max | Waar je op let |
|---|---|---|
| **Naamveld** | 10 | Bevat een zoekwoord (bv. "Boogie · Pokémon kaarten"), want het naamveld is doorzoekbaar |
| **Bio: wie/wat** | 15 | In 1 regel duidelijk wat je doet en voor wie |
| **Bio: waarom volgen** | 15 | Wat krijgt een volger (tips, pulls, deals, verkoop)? |
| **Bio: actie + link** | 10 | Eén duidelijke volgende stap; link werkt en past bij de actie |
| **Profielfoto** | 10 | Herkenbaar op klein formaat: gezicht of strak logo, goed contrast |
| **Highlights** | 10 | 3 tot 6, met duidelijke namen (Verkoop, Pulls, Info), samenhangende covers |
| **Grid (eerste 9)** | 20 | Herkenbare stijl, duidelijke covers, onderwerp in één oogopslag, geen rommel |
| **Vaste pijlers** | 10 | Uit de posts blijkt waar het account over gaat (2 tot 4 terugkerende thema's) |

## Uitvoer

```
Score: 64/100

Naamveld        6/10  <één zin waarom>
Bio: wie/wat   10/15  ...
...

Top 3 verbeteringen (grootste winst eerst):
1. ...
2. ...
3. ...

Nieuwe bio (kopieerbaar, max. 150 tekens):
<regel 1>
<regel 2>
<regel 3>

Nieuw naamveld: <...>
```

Geef 2 bio-varianten als er twijfel is over de toon. Bio's in de stem van `vlaamse-stem`. Max. 1 emoji per regel.

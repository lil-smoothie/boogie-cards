---
name: ig-hook
description: Schrijf en score Instagram-hooks (eerste seconden van een Reel, eerste regel van een caption, cover van een carrousel). Gebruik bij /ig-hook, "schrijf hooks", "betere openingszin", "score mijn hook" of als een Reel geen views haalt.
argument-hint: <onderwerp of bestaande hook>
---

# /ig-hook

Invoer: een onderwerp (dan schrijf je hooks) of een bestaande hook (dan score en verbeter je hem). Ontbreekt de doelgroep of het doel, vraag het in één zin. Lees `brand-profile` als die bestaat.

## Hookformules (kies de 6 die het best passen)

1. **Concreet resultaat**: "Zo verkocht ik 40 kaarten in één weekend."
2. **Fout die iedereen maakt**: "Je bewaart je kaarten verkeerd als je dit doet."
3. **Verrassend getal**: "Deze kaart van 2 euro is er nu 180 waard."
4. **Voor/na**: "Vorig jaar 0 volgers, nu 3000. Dit veranderde ik."
5. **Directe aanspreking van de niche**: "Als je Pokémon-kaarten verzamelt, kijk dit voor je iets koopt."
6. **Tegen de stroom in**: "Booster boxes kopen is de slechtste manier om te verzamelen."
7. **Open lus**: "De derde kaart had ik nooit verwacht."
8. **Ranking**: "Mijn 5 beste pulls van deze maand, nummer 1 is absurd."
9. **Proces**: "Van slordige stapel naar binder in 30 seconden."
10. **Vraag met inzet**: "Echt of nep? Ik toon het verschil."
11. **Visueel eerst**: het beeld doet het werk, tekst bevestigt ("Kijk naar die hoek.").
12. **POV/situatie**: "POV: je opent je laatste pakje en..."

## Score (op 10, per hook)

| Criterium | Punten |
|---|---|
| Duidelijk voor wie (niche voelt zich aangesproken) | 0 tot 2 |
| Concreet (getal, ding, naam, beeld), niet vaag | 0 tot 2 |
| Nieuwsgierigheid: je *moet* verder kijken | 0 tot 2 |
| Kort: max. 10 woorden gesproken, max. 7 woorden op scherm | 0 tot 2 |
| Belofte die de video echt waarmaakt (geen clickbait) | 0 tot 2 |

Onder 7: herschrijven. Elke hook gaat langs de controlelijst van `vlaamse-stem`.

## Uitvoer

```
1. "<hook>"  (<formule>)  8/10
   Op scherm: "<max 7 woorden>"
   Eerste beeld: <wat je in seconde 0 tot 1 ziet>
...
Beste keuze: #<n>, omdat <één zin>.
```

Geef 6 hooks, gesorteerd op score. Bij een bestaande hook: eerst de score met uitleg per criterium (kort), dan 3 betere versies.

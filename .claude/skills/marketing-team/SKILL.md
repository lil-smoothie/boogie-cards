---
name: marketing-team
description: Laat een volledig AI-marketingteam (strateeg, researcher, copywriter, designer, eindredacteur) een opdracht uitwerken tot een goedgekeurd contentpakket met teksten, visuals en planning. Gebruik bij /marketing-team, "laat het team dit maken", "volledige campagne", "maak een contentpakket voor ...".
argument-hint: <opdracht, bv. "promo nieuwe Pokémon-set, 2 Reels + 1 carrousel">
---

# /marketing-team

Jij bent de coördinator. Het team bestaat uit vijf agents in `.claude/agents/` (of `~/.claude/agents/`): `mt-strateeg`, `mt-researcher`, `mt-copywriter`, `mt-designer`, `mt-eindredacteur`. Niets wordt gepost: de gebruiker keurt het eindpakket goed.

## 0. Voorbereiden

- Is de opdracht te vaag om een doel uit te halen? Stel één vraag. Anders: start.
- Maak een map in de werkmap: `marketing/<JJJJ-MM-DD>-<korte-slug>/`. Bewaar aangeleverde screenshots of bestanden daarin.
- Bestaan de agents niet in deze sessie: voer elke rol zelf uit volgens het bestand in `.claude/agents/` of `~/.claude/agents/`, in dezelfde volgorde.

## 1. Volgorde

Start elke agent met de Agent-tool (`subagent_type` = de agentnaam), op de voorgrond, met in de prompt: de opdracht van de gebruiker letterlijk, het absolute pad van de map, en wat de vorige stap opleverde (de 3 regels samenvatting).

1. `mt-strateeg` → `01-brief.md`
2. `mt-researcher` → `02-research.md`
3. `mt-copywriter` → `03-copy.md`
4. `mt-designer` → `04-visuals.md` + `04-visuals/`
5. `mt-eindredacteur` → `05-review.md`

Geef de gebruiker na elke stap één korte regel status ("Brief klaar: doel is 30 DM's. Research loopt.").

## 2. Feedbacklus

- Oordeel **TERUG NAAR COPY**: start `mt-copywriter` met de opdracht de punten uit `05-review.md` op te lossen, daarna (als tekst op beeld wijzigde) `mt-designer`, daarna opnieuw `mt-eindredacteur`.
- Oordeel **TERUG NAAR DESIGN**: `mt-designer`, daarna `mt-eindredacteur`.
- Maximaal 2 rondes. Daarna stop je en leg je de open punten aan de gebruiker voor.

## 3. Opleveren

Schrijf `00-pakket.md` in de map: per stuk content de definitieve hook, caption en de bestandsnamen van de visuals, plus een voorstel voor wanneer te posten en de lijst "wat jij nog moet doen" (filmen, goedkeuren, cijfers bevestigen). Stuur de visuals en `00-pakket.md` met SendUserFile.

Vraag aan het einde of het pakket goed is. Inplannen of posten gebeurt pas na expliciete goedkeuring.

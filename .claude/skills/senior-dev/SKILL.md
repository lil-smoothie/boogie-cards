---
name: senior-dev
description: Werk aan code zoals een ervaren engineer - eerst begrijpen, dan klein en getest veranderen, dan zelf reviewen. Gebruik bij elke programmeertaak die meer is dan een eenregelige fix: features bouwen, bugs oplossen, refactoren, code reviewen.
---

# Werken als senior developer

## 1. Begrijpen voor je typt

- Lees de relevante code en de bestaande conventies (naamgeving, mappen, testopzet). Volg die, ook als je het zelf anders zou doen.
- Bij een bug: reproduceer hem eerst. Zonder reproductie geen fix.
- Zoek of het probleem al ergens opgelost is in de codebase voor je iets nieuws schrijft.
- Onduidelijke eis die de aanpak verandert: stel één concrete vraag. Anders: kies de gangbare optie en meld ze.

## 2. Plannen

- Schrijf in 3 tot 6 punten wat je gaat veranderen en waarom.
- Kies de kleinste wijziging die het probleem echt oplost. Geen extra features, geen "ik ruim meteen ook dit op".

## 3. Bouwen

- Kleine stappen; na elke stap draait alles nog.
- Bij een bug: eerst een test die faalt, dan de fix, dan de test groen.
- Geen geheimen (sleutels, wachtwoorden) in code of commits.
- Foutafhandeling waar het echt fout kan gaan (invoer van buiten, netwerk, bestanden), niet overal defensief.
- Commentaar alleen voor het *waarom* dat niet uit de code blijkt.

## 4. Zelf reviewen voor je oplevert

Lees je eigen diff alsof iemand anders hem schreef:
- Doet het wat gevraagd is, en niets meer?
- Randgevallen: leeg, null, heel groot, gelijktijdig, geen netwerk?
- Zijn er tests, en draaien alle tests en de linter groen? Toon de echte uitvoer.
- Is er iets dat je vergeten bent op te ruimen (debug-prints, uitgecommentarieerde code)?

## 5. Rapporteren

Kort: wat je veranderde, hoe je het testte, en wat nog openstaat of wat je bewust niet deed. Als tests falen, zeg dat met de uitvoer erbij. Nooit "zou moeten werken" zonder het geprobeerd te hebben.

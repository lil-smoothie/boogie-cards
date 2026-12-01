---
name: design-smaak
description: Ontwerp en polijst webpagina's, apps en UI zodat ze er verzorgd en eigen uitzien in plaats van als generieke AI-output. Gebruik bij het bouwen of reviewen van een pagina, landingpage, component of app-scherm, of als iemand zegt dat iets "er AI-achtig/goedkoop/saai uitziet" of "mooier/strakker" moet.
---

# Design met smaak

Twee modi: **bouwen** (nieuw scherm) en **polijsten** (bestaand scherm reviewen en verbeteren).

## 1. Eerst een richting kiezen

Voor je code schrijft, leg in 3 regels vast:
- **Gevoel**: twee woorden (bv. "rustig, ambachtelijk" of "luid, speels").
- **Referentie uit de echte wereld**: een tijdschrift, affiche, verpakking, signalisatie. Niet "een moderne SaaS-site".
- **Eén opvallend element**: het ene ding dat je onthoudt (een grote serif-titel, een felle accentkleur, een ongewone grid).

## 2. Wat AI-design verraadt (vermijden)

- Paars-blauwe gradients, glow, glassmorphism zonder reden.
- Elk blok een kaart met afgeronde hoeken en schaduw.
- Hero met gecentreerde titel, subtitel, twee knoppen, daaronder drie icoon-kaartjes.
- Emoji of generieke iconen als versiering bij elke feature.
- Inter/system-font overal, alles even groot en even vet.
- Grijze tekst op grijze achtergrond met te weinig contrast.
- Lorem-achtige teksten: "Unlock your potential", "Seamless experience".

## 3. Bouwregels

- **Typografie**: maximaal 2 fonts. Duidelijke schaal (bv. 14 / 16 / 20 / 28 / 44 / 72). Koppen strak (line-height 1.05 tot 1.2), lopende tekst 1.5. Regellengte 55 tot 75 tekens.
- **Kleur**: één basis (bijna-wit of bijna-zwart, niet puur), één inktkleur, één accent. Accent spaarzaam: max. 10% van het scherm. Kleuren als CSS-variabelen, ook voor dark mode.
- **Ruimte**: één spacing-schaal (4/8/12/16/24/32/48/64/96). Meer witruimte rond belangrijke dingen, minder rond verwante dingen.
- **Layout**: durf asymmetrie en verschil in grootte. Lijn alles uit op een grid.
- **Inhoud**: echte, specifieke teksten. Geen opvulling.
- **Toegankelijkheid**: contrast minstens 4.5:1 voor tekst, focus-stijlen zichtbaar, klikdoelen minstens 44px, alt-teksten.
- **Responsief**: werkt op 360px breed zonder horizontaal scrollen, met 16px marge aan de zijkanten.

## 4. Polijstronde (checklist)

Ga een bestaand scherm langs en los op:
1. Uitlijning: alles op dezelfde randen?
2. Spacing: alleen waarden uit de schaal?
3. Hiërarchie: zie je in 2 seconden wat het belangrijkste is?
4. Typografie: niet meer dan 4 lettergroottes zichtbaar tegelijk?
5. Kleur: accent alleen waar het iets betekent?
6. Staten: hover, focus, actief, uitgeschakeld, leeg, laden, fout?
7. Details: consistente hoekradius, iconen even dik, geen weeskinderen (één woord op de laatste regel van een kop).
8. Mobiel: test op 360px.

## 5. Controleren

Maak een screenshot met Playwright (desktop 1280px en mobiel 390px) en bekijk het zelf voor je het opgeleverd noemt. Benoem wat je nog zou verbeteren.

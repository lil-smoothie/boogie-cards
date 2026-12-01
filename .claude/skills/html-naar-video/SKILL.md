---
name: html-naar-video
description: Maak korte video's (Reels, TikTok, Shorts, intro's, tekstanimaties, motion graphics) door scènes in HTML/CSS te schrijven en ze frame per frame naar MP4 te renderen. Gebruik voor tekst- en grafische video's waar je volledige controle over typografie en timing wilt, zonder AI-videomodel.
---

# HTML naar video

Werkt lokaal met Playwright (Chromium) en ffmpeg. Geen externe diensten.

## Werkwijze

1. **Script van de video**: per scène wat er te zien is en hoe lang (bv. 0 tot 2s titel, 2 tot 5s drie punten, 5 tot 6s logo). Houd tekst kort: max. 8 woorden per scherm.
2. **HTML schrijven** (één bestand per video):
   - Afmetingen: verticaal 1080x1920 (Reels/TikTok/Shorts), vierkant 1080x1080, liggend 1920x1080.
   - Animeer met CSS `@keyframes` en `animation-delay` voor de timing. Gebruik `forwards` zodat de eindtoestand blijft staan.
   - Voor JavaScript-gestuurde animatie: definieer `window.seek = (ms) => { ... }` die de toestand op tijdstip `ms` tekent. Gebruik geen `setTimeout` of `requestAnimationFrame` voor timing: het script spoelt zelf door de tijd.
   - Alleen lokale of systeemfonts, of fonts ingebed als data-URI, zodat er niets van het net moet komen.
   - Houd 8% marge aan de randen vrij voor de knoppen van TikTok/Instagram (rechts en onderaan nog meer).
   - Design volgens de skill `design-smaak`.
3. **Renderen**:
   ```
   node .claude/skills/html-naar-video/scripts/render.js scene.html uit.mp4 --seconden 6 --fps 30 --breedte 1080 --hoogte 1920
   ```
   Werkt vanuit elke map; `scripts/voorbeeld.html` is een werkend startpunt.
4. **Controleren**: haal een paar stilstaande beelden uit de video en bekijk ze:
   ```
   ffmpeg -loglevel error -i uit.mp4 -vf "select='not(mod(n\,30))'" -vsync vfr frame_%02d.png
   ```
   Klopt timing, leesbaarheid en uitsnede? Pas aan en render opnieuw.
5. **Geluid** (optioneel), alleen met audio waar de gebruiker de rechten op heeft:
   ```
   ffmpeg -i uit.mp4 -i muziek.mp3 -c:v copy -c:a aac -shortest met_geluid.mp4
   ```

## Opmerkingen

- 30 fps volstaat voor social. 6 seconden op 1080x1920 rendert in ongeveer een halve minuut.
- Lever de MP4 aan de gebruiker met SendUserFile.

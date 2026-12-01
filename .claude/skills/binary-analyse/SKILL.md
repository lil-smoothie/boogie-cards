---
name: binary-analyse
description: Analyseer een gecompileerd programma of app-bestand (ELF, Mach-O, PE, .apk, .so, .dylib) met standaard command-line tools om te begrijpen wat het doet, welke bibliotheken het gebruikt en waar een crash zit. Gebruik voor eigen software, debugging, interoperabiliteit, CTF's of malware-analyse in een afgeschermde omgeving.
---

# Binary-analyse

## Grenzen (eerst)

- Alleen op software waar de gebruiker recht op heeft: eigen builds, open source, CTF-opgaven, samples voor defensief onderzoek, of met toestemming van de eigenaar.
- Niet voor het kraken van licenties, omzeilen van DRM of betaalmuren, of het stelen van andermans code of sleutels.
- Voer een onbekend binair bestand nooit uit. Alleen statisch analyseren. Werk in een aparte map in de scratchpad.

## Stappen

1. **Wat is het?**
   `file <bestand>` · `sha256sum <bestand>` · grootte.
   Archief (.apk, .ipa, .jar, .zip): uitpakken met `unzip -d <nieuwe map>`.
2. **Metadata en structuur**
   - ELF: `readelf -h -S -d <bestand>`, `nm -D --defined-only`
   - Alle formaten: `objdump -x <bestand> | head -100`
   - Mach-O (op macOS): `otool -L`, `otool -l`
3. **Strings**
   `strings -n 6 <bestand> | sort -u | head -300`. Zoek naar URL's, foutmeldingen, bestandspaden, versienummers, namen van functies.
4. **Afhankelijkheden**
   Gedeelde bibliotheken (`readelf -d` NEEDED of `otool -L`), geïmporteerde functies.
5. **Disassemblage van wat ertoe doet**
   `objdump -d --no-show-raw-insn <bestand> | less` of beperkt tot een symbool:
   `objdump -d <bestand> --disassemble=<functie>`.
   Begin bij het entry point of bij de functie die de interessante string gebruikt.
6. **Zwaarder geschut indien nodig**
   radare2 (`apt-get install -y radare2`) of Ghidra headless. Installeer alleen als stappen 1 tot 5 niet volstaan, en vraag het eerst.

## Rapport

- Wat het bestand is (formaat, architectuur, compiler indien zichtbaar).
- Wat het lijkt te doen, met bewijs (string, symbool, adres).
- Wat onzeker blijft. Onderscheid duidelijk tussen wat je zag en wat je afleidt.

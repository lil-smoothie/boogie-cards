#!/usr/bin/env python3
"""Haal openbare webpagina's beleefd op en zet ze om naar tekst, links of tabellen.

Respecteert robots.txt, wacht tussen verzoeken, stuurt een generieke User-Agent
en weigert inlog- of betaalpagina's te omzeilen.

Gebruik:
  python3 haal.py <url> [<url> ...] [--modus tekst|links|tabellen|selector] [--css "<selector>"]
                  [--wacht 2] [--max 20] [--uit bestand.json]
"""
import argparse
import json
import sys
import time
import urllib.robotparser
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (compatible; research-script/1.0)"
_robots_cache = {}


def mag_ophalen(url):
    deel = urlparse(url)
    basis = f"{deel.scheme}://{deel.netloc}"
    if basis not in _robots_cache:
        rp = urllib.robotparser.RobotFileParser()
        try:
            r = requests.get(basis + "/robots.txt", headers={"User-Agent": UA}, timeout=15)
            rp.parse(r.text.splitlines() if r.status_code == 200 else [])
        except requests.RequestException:
            rp.parse([])
        _robots_cache[basis] = rp
    return _robots_cache[basis].can_fetch(UA, url)


def verwerk(html, url, modus, css):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    titel = soup.title.get_text(strip=True) if soup.title else ""
    if modus == "links":
        data = sorted({urljoin(url, a["href"]) for a in soup.find_all("a", href=True)
                       if not a["href"].startswith(("#", "mailto:", "javascript:"))})
    elif modus == "tabellen":
        data = []
        for t in soup.find_all("table"):
            rijen = [[c.get_text(" ", strip=True) for c in tr.find_all(["th", "td"])] for tr in t.find_all("tr")]
            data.append([r for r in rijen if r])
    elif modus == "selector":
        data = [el.get_text(" ", strip=True) for el in soup.select(css)]
    else:
        hoofd = soup.find("main") or soup.find("article") or soup.body or soup
        regels = [r.strip() for r in hoofd.get_text("\n").splitlines()]
        data = "\n".join(r for r in regels if r)
    return {"url": url, "titel": titel, "data": data}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("urls", nargs="+")
    p.add_argument("--modus", choices=["tekst", "links", "tabellen", "selector"], default="tekst")
    p.add_argument("--css", help="CSS-selector voor --modus selector")
    p.add_argument("--wacht", type=float, default=2.0, help="seconden tussen verzoeken (min. 1)")
    p.add_argument("--max", type=int, default=20, help="max. aantal pagina's")
    p.add_argument("--uit", help="schrijf resultaat als JSON naar dit bestand")
    a = p.parse_args()
    if a.modus == "selector" and not a.css:
        p.error("--modus selector vraagt --css")
    wacht = max(1.0, a.wacht)

    resultaten = []
    for i, url in enumerate(a.urls[: a.max]):
        if urlparse(url).scheme not in ("http", "https"):
            resultaten.append({"url": url, "fout": "alleen http(s)"})
            continue
        if not mag_ophalen(url):
            resultaten.append({"url": url, "fout": "robots.txt verbiedt dit, overgeslagen"})
            continue
        if i:
            time.sleep(wacht)
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
        except requests.RequestException as e:
            resultaten.append({"url": url, "fout": str(e)})
            continue
        if r.status_code in (401, 402, 403, 429):
            resultaten.append({"url": url, "fout": f"HTTP {r.status_code}: toegang geweigerd of te veel verzoeken, niet omzeilen"})
            continue
        if r.status_code >= 400:
            resultaten.append({"url": url, "fout": f"HTTP {r.status_code}"})
            continue
        r.encoding = r.apparent_encoding or r.encoding
        resultaten.append(verwerk(r.text, r.url, a.modus, a.css))

    uit = json.dumps(resultaten, ensure_ascii=False, indent=2)
    if a.uit:
        with open(a.uit, "w", encoding="utf-8") as f:
            f.write(uit)
        print(f"{len(resultaten)} resultaat/resultaten geschreven naar {a.uit}")
    else:
        print(uit)


if __name__ == "__main__":
    sys.exit(main())

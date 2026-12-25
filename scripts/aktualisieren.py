#!/usr/bin/env python3
"""Holt die neueste Version der Spiele aus ihren eigenen Repos in spiele/<ordner>/.

Aufruf:  python3 scripts/aktualisieren.py            (alle Spiele)
         python3 scripts/aktualisieren.py vogelflug  (nur ein Spiel)

Genommen wird immer der Branch mit dem neuesten Commit (nicht nur main).
Google Fonts werden durch die lokalen Schriften in fonts/ ersetzt.
Bricht ab, wenn ein Spiel danach noch etwas von fremden Servern lädt.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ordner: (repo, {quelle im repo: ziel im ordner})
SPIELE = {
    "vogelflug":          ("vogelspiel",         {"index.html": "index.html"}),
    "schneeballschlacht": ("Schneeballschlacht", {"index.html": "index.html", "icons": "icons", "lib": "lib",
                                                  "manifest.webmanifest": "manifest.webmanifest"}),
    "motorwerkstatt":     ("Motorspiel",         {"motorspiel.html": "index.html"}),
    "mein-kaetzchen":     ("katzenspiel",        {"index.html": "index.html"}),
    "wolkenretter":       ("hubschrauberspiel",  {"index.html": "index.html"}),
    "ritterburg":         ("Ritterspiel",        {"Ritterburg.html": "index.html"}),
    "laser-werkstatt":    ("Laserspiel",         {"index.html": "index.html", "css": "css", "js": "js", "assets": "assets",
                                                  "manifest.webmanifest": "manifest.webmanifest"}),
    "laserflugzeug":      ("Laserflugzeug",      {"index.html": "index.html", "style.css": "style.css", "js": "js",
                                                  "fonts": "fonts", "icons": "icons", "manifest.webmanifest": "manifest.webmanifest",
                                                  "version.json": "version.json"}),
    "weihnachtsflieger":  ("Yannickspiel",       {"index.html": "index.html", "manifest.json": "manifest.json",
                                                  "icon-192.png": "icon-192.png", "icon-512.png": "icon-512.png"}),
}

# Google-Fonts-Familie -> (Datei in fonts/, CSS-Zusatz)
SCHRIFTEN = {
    "Baloo 2": ("Baloo2.woff2", "font-weight:400 800;"),
    "Fredoka": ("Fredoka.woff2", "font-weight:300 700;font-stretch:75% 125%;"),
    "Lilita One": ("LilitaOne.woff2", "font-weight:400;"),
    "Nunito": ("Nunito.woff2", "font-weight:200 1000;"),
}

GF_LINK = re.compile(r'[ \t]*<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*\n?', re.I)
EXTERN = re.compile(r'(?:src|href)\s*=\s*["\']https?://|url\(\s*["\']?https?://|@import\s+["\']?(?:url\()?\s*["\']?https?://', re.I)


def schriften_lokal(html, name):
    familien = set()
    for link in GF_LINK.findall(html):
        for fam in re.findall(r'family=([^:&"\']+)', link):
            familien.add(fam.replace("+", " "))
    if not GF_LINK.search(html):
        return html
    regeln = []
    for fam in sorted(familien):
        if fam not in SCHRIFTEN:
            sys.exit(f"{name}: Schrift '{fam}' fehlt in fonts/. Bitte erst lokal ablegen und in SCHRIFTEN eintragen.")
        datei, extra = SCHRIFTEN[fam]
        regeln.append(f"@font-face{{font-family:'{fam}';src:url('../../fonts/{datei}') format('woff2');{extra}font-display:swap}}")
    ersatz = f"<style>{''.join(regeln)}</style>\n" if regeln else ""
    html = GF_LINK.sub("", html, count=0)
    return html.replace("<style>", ersatz + "<style>", 1) if ersatz else html


def main():
    auswahl = sys.argv[1:] or list(SPIELE)
    for ordner in auswahl:
        if ordner not in SPIELE:
            sys.exit(f"Unbekanntes Spiel '{ordner}'. Bekannt: {', '.join(SPIELE)}")
    with tempfile.TemporaryDirectory() as tmp:
        for ordner in auswahl:
            repo, dateien = SPIELE[ordner]
            quelle = Path(tmp) / repo
            subprocess.run(["git", "clone", "-q", "--depth", "1", "--no-single-branch",
                            f"https://github.com/Chriss-Top/{repo}.git", str(quelle)], check=True)
            neuester = subprocess.run(["git", "-C", str(quelle), "for-each-ref", "--sort=-committerdate",
                                       "--count=1", "--format=%(refname:short)", "refs/remotes/origin/"],
                                      capture_output=True, text=True, check=True).stdout.strip()
            subprocess.run(["git", "-C", str(quelle), "checkout", "-q", "--detach", neuester], check=True)
            stand = subprocess.run(["git", "-C", str(quelle), "log", "-1", "--format=%h %cs %s"],
                                   capture_output=True, text=True).stdout.strip() + f" [{neuester}]"
            ziel = ROOT / "spiele" / ordner
            for von, nach in dateien.items():
                q, z = quelle / von, ziel / nach
                if z.is_dir():
                    shutil.rmtree(z)
                if q.is_dir():
                    shutil.copytree(q, z)
                else:
                    z.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(q, z)
            for html_datei in ziel.rglob("*.html"):
                html = schriften_lokal(html_datei.read_text(encoding="utf-8"), ordner)
                html_datei.write_text(html, encoding="utf-8")
                treffer = EXTERN.search(html)
                if treffer:
                    sys.exit(f"{ordner}: lädt noch Inhalte von fremden Servern ({treffer.group(0)}...). Bitte prüfen.")
            print(f"{ordner}: aktualisiert aus {repo} ({stand})")


if __name__ == "__main__":
    main()

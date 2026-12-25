# Unsere Spiele

Startseite mit unseren selbstgemachten Browserspielen für Kinder, veröffentlicht über GitHub Pages unter https://chriss-top.github.io/

## Aufbau

- `index.html`: Startseite mit allen Spielen
- `datenschutz.html`: Datenschutzerklärung (kein Impressum, solange die Seite rein privat und kostenlos ist; bei Spenden, Werbung oder Verkauf wieder ergänzen)
- `spiele/<name>/`: je ein Spiel (Kopie aus dem jeweiligen Spiele-Repo)
- `fonts/`: lokal eingebundene Schriften mit Lizenzen
- `CREDITS.md`: fremde Bestandteile und ihre Lizenzen

## Spiele und Herkunft

| Spiel | Ordner | Quelle |
|---|---|---|
| Vogelflug | `spiele/vogelflug/` | Chriss-Top/vogelspiel |
| Schneeballschlacht | `spiele/schneeballschlacht/` | Chriss-Top/Schneeballschlacht (Google Fonts durch lokale Schrift ersetzt) |
| Motorwerkstatt | `spiele/motorwerkstatt/` | Chriss-Top/Motorspiel |
| Mein Kätzchen | `spiele/mein-kaetzchen/` | Chriss-Top/katzenspiel (Google Fonts durch lokale Schrift ersetzt) |
| Wolkenretter | `spiele/wolkenretter/` | Chriss-Top/hubschrauberspiel |
| Ritterburg | `spiele/ritterburg/` | Chriss-Top/Ritterspiel (`Ritterburg.html`, ohne Kitzelburg) |
| Laser-Werkstatt | `spiele/laser-werkstatt/` | Chriss-Top/Laserspiel |
| Laserflugzeug | `spiele/laserflugzeug/` | Chriss-Top/Laserflugzeug |
| Weihnachtsflieger | `spiele/weihnachtsflieger/` | Chriss-Top/Yannickspiel (Google Fonts durch lokale Schriften ersetzt) |

## Regeln für neue Spiele

- Nur eigene Inhalte oder frei lizenzierte (CC0, CC-BY) Grafiken, Sounds und Schriften, in `CREDITS.md` eintragen.
- Keine Namen, Figuren oder Marken bekannter Spiele, Filme, Sportler oder Firmen.
- Keine Inhalte von fremden Servern laden (keine Google Fonts, CDNs, Tracking, Werbung).
- Keine Konten, Chats oder Käufe.

## Spiele aktualisieren

Die Spiele werden nicht automatisch übernommen. Neue Versionen holt man auf Zuruf:

```sh
python3 scripts/aktualisieren.py            # alle Spiele
python3 scripts/aktualisieren.py vogelflug  # nur ein Spiel
```

Das Skript holt die neueste Version aus dem jeweiligen Spiele-Repo (Branch mit dem neuesten Commit), ersetzt Google Fonts durch die lokalen Schriften und bricht ab, wenn ein Spiel noch etwas von fremden Servern lädt. Danach prüfen und committen. Ein neues Spiel wird in `SPIELE` im Skript und als Karte in `index.html` eingetragen.

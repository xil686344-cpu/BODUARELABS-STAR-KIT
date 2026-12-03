[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# STAR-KIT — geteilte Offline-Engines für den 99-App-Zug

`★ Geteilte Bausteine (neue Generation, zu prüfen).`

Sechs kleine ehrliche Engines, kein Netz, keine falsche KI. Jedes App-Repo enthält nur die Engines, die es braucht, plus sein eigenes `data.json`.

- `kit/store.py` — atomarer JSON-Speicher (laden/speichern).
- `kit/checklist.py` — Schritte mit Häkchen, Dauer, Fortschritt, ETA.
- `kit/diary.py` — Einträge mit Zeit, Fotopfaden und Tags, JSON-Export.
- `kit/inventory.py` — Artikel mit Menge/Ablauf/Besitzer/Box, Leihen, Warnungen.
- `kit/phrases.py` — mehrsprachige Satzkarten mit Suche.
- `kit/docside.py` — Original + einfache Version von dir, nebeneinander, plus Lesbarkeitsstats (schreibt deinen Text nie um).

Test: `python -m pytest kit/tests/ -q`. CI läuft bei jedem Push.

MIT — siehe `LICENSE`.

## Monterey auf Mac Pro 2013 (Trashcan): TIPPS und WORKAROUNDS

Gedacht für diesen Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-Kern-Xeon, 64 GB RAM, doppelte AMD FirePro D500 — mit macOS Monterey (12.x)**, dem letzten offiziellen macOS für dieses Gerät. Catalina wird weiterhin unterstützt: unten zusätzliche Hinweise für Monterey.

- **Auf Monterey**: reine Engines ohne Abhängigkeiten — einfaches `python3` (Intel von python.org) reicht zum Testen, nichts zu installieren.
- **Komplett offline**: kein Netz, keine Modelle, kein Konto — läuft überall, Trashcan inklusive.
- **WORKAROUND**: Falls ein Import scheitert, prüfe, ob du Python aus dem App-Ordner startest (`cd` ins Repo vor `python3`).

<p align="center">BoduareLabs ©</p>

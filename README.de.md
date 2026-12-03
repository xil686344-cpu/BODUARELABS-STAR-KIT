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

<p align="center">BoduareLabs ©</p>

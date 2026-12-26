# STAR-KIT — shared offline engines for the 99-app train

`★ Shared building blocks (new generation, to be reviewed).`

Six small honest engines, no network, no fake AI. Every app repo vendors
only the engines it needs plus its own `data.json`.

- `kit/store.py` — atomic JSON file store (load/save).
- `kit/checklist.py` — steps with done flags, durations, progress, ETA.
- `kit/diary.py` — timestamped entries with photo paths and tags, JSON export.
- `kit/inventory.py` — items with qty/expiry/owner/box, loans, expiry alerts.
- `kit/phrases.py` — multilingual phrase cards with search.
- `kit/docside.py` — original + human-written simple version side by side,
  plus readability stats (never machine-rewrites your text).

Test: `python -m pytest kit/tests/ -q`. CI runs it on every push.


## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **On Monterey**: pure engines with zero dependencies — plain `python3` (python.org Intel) is enough to test them, nothing to install.
- **Fully offline**: no network, no models, no account — they run anywhere, Trashcan included.
- **WORKAROUND**: if an import fails, check you're launching Python from the app folder (`cd` into the repo before `python3`).

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".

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

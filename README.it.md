# STAR-KIT — motori offline condivisi per il treno delle 99 app

`★ Blocchi condivisi (nuova generazione, da ricontrollare).`

Sei piccoli motori onesti, senza rete, senza IA fasulla. Ogni app copia
solo i motori che usa più il suo `data.json`.

- `kit/store.py` — archivio JSON con scrittura atomica.
- `kit/checklist.py` — passi con flag, durate, avanzamento, ETA.
- `kit/diary.py` — voci datate con foto e tag, export JSON.
- `kit/inventory.py` — oggetti con quantità/scadenza/proprietario/contenitore, prestiti, avvisi.
- `kit/phrases.py` — schede frase multilingua con ricerca.
- `kit/docside.py` — originale + versione semplice scritta da te, affiancati,
  più statistiche di leggibilità (non riscrive mai nulla da solo).

Test: `python -m pytest kit/tests/ -q`. La CI lo esegue a ogni push.

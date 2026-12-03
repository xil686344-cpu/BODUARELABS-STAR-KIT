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


## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **Su Monterey**: motori puri senza dipendenze — basta `python3` (python.org Intel) per testarli, niente da installare.
- **Tutto offline**: nessuna rete, nessun modello, nessun account — girano ovunque, Trashcan incluso.
- **WORKAROUND**: se un'import fallisce, controlla di lanciare Python dalla cartella dell'app (`cd` nella repo prima di `python3`).

# KIT — mappa dei cluster per le 99 app

I motori vivono in `kit/` e ogni app li vendorizza (copia i file che usa).
Ordine di costruzione: MAGAZZINO → PROCEDURE → DIARIO → FRASI → AGENDA →
DOCUMENTI → FIDUCIA → STUDIO → TERRITORIO → VOCE → resto.

| Motore | Serve a (idee) |
|---|---|
| store.py | tutte |
| inventory.py | 14, 18, 27, 54, 63, 67, 69 |
| checklist.py | 4, 23, 25, 29, 35, 53, 59, 66, 79 |
| diary.py | 11, 12, 20, 26, 46, 50, 51, 52, 57, 60, 68, 80, 95 |
| phrases.py | 9, 16, 28, 73, 75, 92, 93, 97 |
| docside.py | 8, 64, 78, 82, 86 |

Agenda, studio, territorio, voce e fiducia riusano store+diary+checklist
con un `data.json` dedicato per app. Niente rete, niente IA fasulla.

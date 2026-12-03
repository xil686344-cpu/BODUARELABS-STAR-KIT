[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# STAR-KIT — moteurs hors-ligne partagés pour le train de 99 apps

`★ Briques partagées (nouvelle génération, à vérifier).`

Six petits moteurs honnêtes, sans réseau, sans fausse IA. Chaque repo d'app inclut seulement les moteurs dont elle a besoin plus son propre `data.json`.

- `kit/store.py` — stockage JSON atomique (charger/enregistrer).
- `kit/checklist.py` — étapes avec coches, durées, progrès, ETA.
- `kit/diary.py` — entrées horodatées avec photos et étiquettes, export JSON.
- `kit/inventory.py` — articles avec quantité/péremption/propriétaire/boîte, prêts, alertes.
- `kit/phrases.py` — fiches de phrases multilingues avec recherche.
- `kit/docside.py` — original + version simple écrite par toi, côte à côte, plus stats de lisibilité (ne réécrit jamais ton texte).

Test : `python -m pytest kit/tests/ -q`. La CI l'exécute à chaque push.

MIT — voir `LICENSE`.

## Monterey sur Mac Pro 2013 (Trashcan) : TIPS et SOLUTIONS

Pensé pour ce Mac : **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6 cœurs, 64 Go de RAM, double AMD FirePro D500 — sous macOS Monterey (12.x)**, le dernier macOS officiel pour cette machine. Catalina reste pris en charge : ci-dessous des notes pour Monterey.

- **Sur Monterey** : moteurs purs sans dépendances — simple `python3` (Intel de python.org) suffit pour les tester, rien à installer.
- **100 % hors-ligne** : sans réseau, sans modèles, sans compte — ça tourne partout, Trashcan inclus.
- **WORKAROUND** : si un import échoue, vérifie que tu lances Python depuis le dossier de l'app (`cd` dans le dépôt avant `python3`).

<p align="center">BoduareLabs ©</p>

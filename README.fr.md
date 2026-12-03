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

<p align="center">BoduareLabs ©</p>

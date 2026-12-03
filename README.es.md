[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# STAR-KIT — motores offline compartidos para el tren de 99 apps

`★ Bloques de construcción compartidos (nueva generación, por revisar).`

Seis motores pequeños y honestos, sin red, sin IA falsa. Cada repo de app incluye solo los motores que necesita más su propio `data.json`.

- `kit/store.py` — almacén de JSON atómico (cargar/guardar).
- `kit/checklist.py` — pasos con marcas, duraciones, progreso, ETA.
- `kit/diary.py` — entradas con fecha, rutas de fotos y etiquetas, export JSON.
- `kit/inventory.py` — artículos con cantidad/caducidad/dueño/caja, préstamos, alertas.
- `kit/phrases.py` — tarjetas de frases multilingües con búsqueda.
- `kit/docside.py` — original + versión simple escrita por ti, lado a lado, más estadísticas de legibilidad (nunca reescribe tu texto).

Prueba: `python -m pytest kit/tests/ -q`. CI lo ejecuta en cada push.

MIT — ver `LICENSE`.

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **En Monterey**: motores puros sin dependencias — basta `python3` (Intel de python.org) para probarlos, nada que instalar.
- **Todo offline**: sin red, sin modelos, sin cuenta — corren en todas partes, Trashcan incluido.
- **WORKAROUND**: si un import falla, comprueba que lanzas Python desde la carpeta de la app (`cd` al repo antes de `python3`).

<p align="center">BoduareLabs ©</p>

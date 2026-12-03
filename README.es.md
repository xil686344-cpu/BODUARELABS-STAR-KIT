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

<p align="center">BoduareLabs ©</p>

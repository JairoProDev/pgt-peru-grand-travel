# PAQUETES MODELO 2026 — fuente de verdad

Empieza por **[CEREBRO.md](./CEREBRO.md)**.

```
paquetes-modelo-2026/
├── CEREBRO.md              ← índice ejecutivo
├── raw/                    ← binarios Drive (gitignored)
├── csvs/                   ← tablas máquina
├── extracted/              ← JSON por xlsx/pptx
├── fichas/                 ← una ficha por producto
├── informes/               ← análisis
└── manifest/               ← árbol Drive + sitemaps WP
```

Regenerar: `python3 pgt-web/scripts/google/download-paquetes-modelo.py` luego `build-paquetes-cerebro.py` luego este script.


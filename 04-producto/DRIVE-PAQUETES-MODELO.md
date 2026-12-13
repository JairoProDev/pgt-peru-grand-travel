# Drive — PAQUETES MODELO (estructura real ventas)

Actualizado: 2026-09-02 · Fuente: atendimento@ OAuth + carpeta `1HES1JGrsNAkvJlXEDcTmZTHcyir6QI-v`

**Fuente de verdad extraída (si se pierde Drive):** [`datos/paquetes-modelo-2026/CEREBRO.md`](./datos/paquetes-modelo-2026/CEREBRO.md)

Snapshot local: 117 carpetas · 247 archivos · cotizadores parseados · fichas por producto · gaps web.

## No es un solo Excel

Ventas **no** tiene un único “OTAS spreadsheet” con todo. Hay **capas distintas**:

| Capa | Qué es | Formato | Para qué sirve |
|------|--------|---------|----------------|
| **A — Tarifario / OTAS** | Precios netos, márgenes, OTAs | 1 Google Sheet (cuando exista) | Actualizar `priceFrom` en web |
| **B — PAQUETES MODELO** | Fichas comerciales por programa | Carpeta → subcarpeta → `.xlsx` + `.pptx` | Cotizar, vender, decks |
| **C — Unbranded 2026** | Decks B2B sin marca | Slides | Agencias |
| **D — TARIFARIO GENERAL 2026** | Tabla precios año | Sheet / Excel | Referencia ventas |

El pipeline `merge-precios-otas.py` es solo para **capa A**.  
Las carpetas que mostraste son **capa B**.

---

## Árbol PAQUETES MODELO (atendimento@)

Carpeta raíz (Compartidos conmigo):

```
PAQUETES MODELO 20…
├── PROGRAMAS EN INGLES      → mercado perugrandtravel.com
├── PROGRAMAS EN PORTUGUES   → mercado machupicchupacotes.com
├── PROGRAMAS EN ESPAÑOL     → mercado viajesmachupicchutours.com
├── Programas con Experiencia
└── SERVICIOS ADICIONALES
```

**ID carpeta raíz** (de la URL Drive): `1HES1JGrsNAkvJlXEDcTmZTHcyir6QI-v`

### Dentro de PROGRAMAS EN INGLES (ejemplo)

```
PROGRAMAS EN INGLES/
├── Peru Grand Deluxe tours/
├── CUSCO TREKS/
├── Day tours/
├── 9D Peru explore the culture with Amazon rainforest/
│   ├── 9D Perú Cultura Viva INKATERRA.xlsx
│   ├── Copia de 9D Perú Cultura Viva INKATERRA.xlsx   ← duplicado; usar el más reciente
│   └── 9D Peru explore the culture….pptx
├── 8D Machu Picchu Extreme Challenge/
│   ├── 8d Desafio Extremo Machu Picchu.xlsx
│   ├── Copia de 8d Desafio Extremo….xlsx
│   └── 8d Desafio Extremo….pptx
└── … (1 carpeta ≈ 1 producto)
```

PT y ES tienen la misma lógica + `PPT Portugues.pptx` / `PPT Español.pptx` en la raíz del idioma.

---

## Mapeo idioma → dominio → repo

| Carpeta Drive | Idioma | Dominio | Web hoy |
|---------------|--------|---------|---------|
| PROGRAMAS EN INGLES | EN | perugrandtravel.com | pgt-web + Drupal |
| PROGRAMAS EN PORTUGUES | PT | machupicchupacotes.com | WordPress |
| PROGRAMAS EN ESPAÑOL | ES | viajesmachupicchutours.com | WordPress |
| *(IT no en esta carpeta)* | IT | viaggiomachupicchu.it | WordPress |

---

## Qué extraer de cada `.xlsx` (futuro script)

Por programa, priorizar **un** xlsx (el más reciente, sin “Copia de” si el original está actualizado):

- Nombre comercial / días
- Precio USD (si hay columna)
- Hoteles / categoría
- Slug web (cruzar con `catalogo-tours.csv`)

Los `.pptx` son para ventas — no automatizar a web sin revisión humana.

---

## Inventario en repo (próximo paso)

```bash
# Cuando Drive MCP esté autorizado (atendimento@):
# El agente puede listar y exportar manifest →
# pgt/04-producto/datos/drive-inventario-YYYY-MM-DD.json
```

Ver guía: `pgt-web/docs/GUIA-CONEXION-GOOGLE.md` → FASE 6.

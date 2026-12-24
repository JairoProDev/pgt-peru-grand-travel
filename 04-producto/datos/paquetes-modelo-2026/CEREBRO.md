# Cerebro PAQUETES MODELO 2026

**Fuente de verdad operativa de producto** · snapshot 2026-09-02

Drive origen: carpeta [PAQUETES MODELO 2026 - COTI](https://drive.google.com/drive/folders/1HES1JGrsNAkvJlXEDcTmZTHcyir6QI-v) (dueño: coordinacion@perugrandtravel.com · acceso: atendimento@).

Vigencia comercial: **todo 2026**. Cristina (consultor de ventas) confirma que se actualiza **una vez al año** con nuevos precios de hoteles y aliados. Recién en 2027 se reemplaza este cerebro.

## Cómo usar esto

| Necesitas | Archivo |
|-----------|---------|
| Entender el mapa completo | este archivo + `informes/ARBOL-DRIVE.md` |
| Ver un producto | `fichas/{slug}.md` |
| Precios por categoría | `csvs/precios-por-categoria.csv` |
| Hoteles por ciudad/categoría | `csvs/hoteles-por-categoria.csv` |
| Día a día del cotizador | `csvs/itinerarios-dias.csv` |
| Qué está mal en la web | `informes/GAPS-WEB-WP.md` |
| Por qué EN ≠ ES ≠ PT | `informes/DIFERENCIAS-IDIOMAS.md` |
| Binarios originales | `raw/` (xlsx/pptx, no git) |

## Números del snapshot

- Carpetas Drive: **117** · Archivos: **247** · ~**1.22 GB**
- Cotizadores xlsx/xls descargados: **122** (47 son `Copia de`)
- Filas de precio extraídas: **487** · días de itinerario: **3596** · hoteles: **3175**
- Familias de producto definidas: **53**
- Tours JSON EN (pgt-web): **70**
- WP sitemaps: EN 69 tours · ES 61 · PT 54 · IT 33 (IT **no está** en esta carpeta Drive)

## Qué es cada capa (no confundir)

| Capa | Qué es | Dónde vive |
|------|--------|------------|
| **A — Tarifario / OTAS** | Precios netos + margen para OTAs (Viator etc.) | Sheet `Precios de productos` — **solo ~10 day tours PT** a sep 2026 |
| **B — PAQUETES MODELO** ← ESTE CEREBRO | Ficha comercial + cotizador por programa | Drive → `raw/` + CSVs aquí |
| **C — Unbranded 2026** | Decks B2B sin marca | Otra carpeta Drive |
| **D — TARIFARIO GENERAL 2026** | Tabla anual | Otra carpeta Drive |
| **Web pública** | Copy SEO + precio `priceFrom` (doble TURISTICO histórico scrape WP) | `pgt-web/src/content/tours/*.json` y WP PT/ES/IT |

Los `.xlsx` son **cotizadores de costo** (línea a línea: transfers, tours, entradas, hoteles) con pestañas por categoría hotelera. Los `.pptx` son **decks de venta** (itinerario narrado, fotos). Treks regulados (Inca Trail, Salkantay, Lares, Jungle, Choquequirao) en Drive son **casi solo PPTX**.

## Fórmula de venta (leída del Excel, no inventada)

En la hoja TURISTICO (y equivalentes), las últimas filas hacen:

1. `COSTO` = suma `PRIX X PAX` + (suma `PRIX GRUPO` / n pax)
2. `UTILIDAD` = costo × **25%** (columnas 1–3 pax). Existe otra columna con **42%** (cálculo PAX).
3. `BACK UP` = **8%** sobre el precio con utilidad
4. `FINAL` = `ROUNDUP`

Traducción: **precio de venta doble ≈ costo × 1.25 × 1.08**.
El sheet OTAS usa márgenes 22–32% en day tours y Ricardo habla de 42% — conviven **tres lógicas**. Hasta que Ops unifique, el cotizador PAQUETES MODELO es la fuente para paquetes multi-día.

**Categorías hoteleras** (pestañas): SUPER ECONÓMICO · ECONÓMICO · TURÍSTICO · PRIMERA · PREMIUM · LUJO · SIN HOTEL. Hay pestañas basura (`PRIMERA..`, `LUJO0`) copiadas del template.

## Mapa mental (ramificación)

```mermaid
flowchart TD
  root[PAQUETES MODELO 2026]
  root --> en[EN perugrandtravel.com]
  root --> pt[PT machupicchupacotes.com]
  root --> es[ES viajesmachupicchutours.com]
  root --> exp[Experiencias]
  root --> svc[Servicios adicionales]
  en --> enMP[MP 1D-8D]
  en --> enCir[Circuitos 7D-17D]
  en --> enTrek[CUSCO TREKS PPTX]
  en --> enLux[Grand Deluxe]
  pt --> ptMP[MP + Réveillon + picnic]
  pt --> ptCir[Circuitos + 11D Fascinante]
  pt --> ptTrek[Trilhas PPTX]
  pt --> ptDay[Day tours 2026]
  es --> esMP[Subconjunto MP]
  es --> esCir[Circuitos sin 12D ni deluxe]
  es --> esTrek[Camino Inca PPTX]
  exp --> mistico[Perú Místico]
  exp --> boda[Casamento andino]
  exp --> terapia[Terapia alpacas]
```

## Árbol comercial

```
PAQUETES MODELO 2026 - COTI
├── PROGRAMAS EN INGLES     → perugrandtravel.com (pgt-web)
├── PROGRAMAS EN PORTUGES   → machupicchupacotes.com (WP)
├── PROGRAMAS EN ESPAÑOL    → viajesmachupicchutours.com (WP)
├── Programas con Experiencia  → add-ons / mistico / casamento / terapia
└── SERVICIOS ADICIONALES      → folletos PNG (no cotizador)
```

Italia (`viaggiomachupicchu.it`, 33 tours WP) **no tiene carpeta** aquí.

## Familias de producto

| ID | Días | Tipo | EN | ES | PT | Slug web |
|----|------|------|----|----|----|----------|
| `mp-1d` | 1D | machu-picchu | ✓ | ✓ | ✓ | `machu-picchu-full-day` |
| `mp-2d-incredible` | 2D | machu-picchu | ✓ | — | ✓ | `incredible-machu-picchu-2d` |
| `sv-mp-2d` | 2D | machu-picchu | — | ✓ | ✓ | `sacred-valley-machu-picchu-2d` |
| `mp-3d-express` | 3D | machu-picchu | ✓ | ✓ | ✓ | `machu-picchu-express-3d` |
| `mp-4d-moderate` | 4D | machu-picchu | ✓ | ✓ | ✓ | `machu-picchu-moderate-4d` |
| `mp-5d-classic` | 5D | machu-picchu | ✓ | ✓ | ✓ | `classic-machu-picchu-5d` |
| `mp-5d-reveillon` | 5D | estacional | — | — | ✓ | `—` |
| `mp-6d-humantay` | 6D | machu-picchu | ✓ | ✓ | ✓ | `machu-picchu-humantay-lake-6d` |
| `cusco-7d` | 7D | circuito | ✓ | ✓ | ✓ | `spectacular-cusco-7-days` |
| `mp-7d-incredible` | 7D | machu-picchu | ✓ | ✓ | ✓ | `incredible-experience-machu-picchu-7d` |
| `lima-cusco-7d` | 7D | circuito | ✓ | ✓ | ✓ | `colonial-lima-and-sacred-land-of-the-incas-7d` |
| `mp-7d-picnic` | 7D | experiencia | — | — | ✓ | `machu-picchu-experience-picnic-with-llamas-7d` |
| `mp-8d-challenge` | 8D | machu-picchu | ✓ | ✓ | ✓ | `machu-picchu-challenge-8d` |
| `mp-8d-extreme` | 8D | machu-picchu | ✓ | — | ✓ | `machu-picchu-extreme-challenge` |
| `mp-8d-unforgettable` | 8D | machu-picchu | ✓ | ✓ | ✓ | `unforgettable-machu-picchu-8d` |
| `inca-encounters-8d` | 8D | circuito | ✓ | ✓ | ✓ | `inca-encounters-8d` |
| `inca-amazon-8d` | 8D | combinado | ✓ | — | — | `short-inca-trail-with-amazon-rainforest-8d` |
| `lepavin-8d` | 8D | b2b | — | — | ✓ | `—` |
| `lima-huacachina-9d` | 9D | circuito | ✓ | — | ✓ | `colonial-lima-huacachina-and-sacred-land-of-the-incas-9-days` |
| `cultura-amazon-9d` | 9D | combinado | ✓ | ✓ | — | `peru-amazon-rainforest-9d` |
| `spectacular-10d` | 10D | circuito | ✓ | ✓ | ✓ | `spectacular-peru-10d` |
| `gastro-10d` | 10D | circuito | ✓ | ✓ | ✓ | `gastronomic-and-historic-peru-10d` |
| `origins-10d` | 10D | circuito | ✓ | ✓ | — | `origins-of-the-incas-10d` |
| `fascinante-11d` | 11D | aventura | — | — | ✓ | `fascinating-adventure-challenge-in-the-andes-11-days` |
| `wonderful-12d` | 12D | circuito | ✓ | — | ✓ | `wonderful-peru-12-days` |
| `maravillas-13d` | 13D | combinado | ✓ | ✓ | — | `wonder-of-peru-coast-andes-and-rainforest-13d` |
| `misterios-16d` | 16D | circuito | ✓ | ✓ | ✓ | `origins-and-mysteries-of-the-andes-16d` |
| `huaraz-17d` | 17D | circuito | ✓ | ✓ | ✓ | `hidden-treasures-huaraz-17d` |
| `deluxe-belmond-5d` | 5D | luxury | ✓ | — | — | `grand-deluxe-cusco-machu-picchu-by-belmond-5-days` |
| `deluxe-casa-andina-5d` | 5D | luxury | ✓ | — | — | `grand-deluxe-cusco-machu-picchu-by-casa-andina-hotels-5-days` |
| `deluxe-inkaterra-5d` | 5D | luxury | ✓ | — | — | `grand-deluxe-cusco-machu-picchu-by-inkaterra-hotels-5-days` |
| `deluxe-luxury-5d` | 5D | luxury | ✓ | — | — | `grand-deluxe-cusco-machu-picchu-by-luxury-collection-hotels-5-days` |
| `deluxe-belmond-train-6d` | 6D | luxury | ✓ | — | — | `—` |
| `deluxe-lima-7d` | 7D | luxury | ✓ | — | — | `peru-grand-deluxe-lima-cusco-machu-picchu-7days` |
| `deluxe-andean-explorer-10d` | 10D | luxury | ✓ | — | — | `peru-grand-deluxe-by-belmond-andean-explorer-10-days` |
| `inca-short-2d` | 2D | trek | ✓ | ✓ | ✓ | `short-inca-trail-2d` |
| `inca-sv-3d` | 3D | trek | ✓ | ✓ | — | `sacred-valley-short-inca-trail-3d` |
| `inca-classic-4d` | 4D | trek | ✓ | ✓ | ✓ | `classic-inca-trail-4d` |
| `inca-classic-7d` | 7D | trek | — | ✓ | — | `classic-inca-trail-7-days` |
| `salkantay-4d` | 4D | trek | ✓ | ✓ | ✓ | `salkantay-trek-4-days` |
| `salkantay-5d` | 5D | trek | ✓ | ✓ | ✓ | `the-classic-salkantay-trek-5d` |
| `lares-4d` | 4D | trek | ✓ | ✓ | ✓ | `lares-trek-4d` |
| `jungle-4d` | 4D | trek | ✓ | ✓ | ✓ | `inca-jungle-trek-4d` |
| `choque-5d` | 5D | trek | ✓ | ✓ | ✓ | `choquequirao-trek-5d` |
| `humantay-salk-2d` | 2D | trek | ✓ | — | ✓ | `trek-humantay-salkantay-2d` |
| `ballestas-1d` | 1D | day-tour | ✓ | ✓ | ✓ | `ballestas-huacachina-islands-full-day` |
| `day-tours-cusco` | 1D | day-tour | ✓ | ✓ | ✓ | `—` |
| `inti-raymi` | 1D | estacional | — | — | ✓ | `inti-raymi-full-day` |
| `exp-mistico-10d` | 10D | experiencia | — | — | ✓ | `—` |
| `exp-casamento-8d` | 8D | experiencia | — | — | ✓ | `—` |
| `exp-terapia-8d` | 8D | experiencia | — | — | ✓ | `—` |
| `exp-llamas` | 1D | experiencia | — | — | ✓ | `—` |
| `exp-pachamama` | 1D | experiencia | — | — | ✓ | `—` |

Detalle de nombres y notas: `informes/MAPEO-FAMILIAS.md`.

## Hallazgos que no se pueden perder

1. **El Excel no está traducido.** En carpetas EN y ES el `.xlsx` casi siempre se llama y está escrito en **portugués** (o mixto). Lo que cambia por idioma es el **PPTX** (deck). Implicación: costos y hoteles son **globales**; el copy de venta es local.
2. **El mix de catálogo NO es el mismo en 3 idiomas.** PT tiene Réveillon, Lepavin, pícnic con llamas, 11D Fascinante y más day tours Lima. EN tiene Grand Deluxe (Belmond/Inkaterra/Casa Andina/Luxury Collection) y el 8D Inca Trail + Amazonía. ES es el catálogo más corto (sin 12D, sin deluxe, sin extreme, sin 9D Huacachina).
3. **Hay 47 archivos `Copia de`.** Son duplicados de cotizador. Usar el original (sin prefijo), más reciente por `modifiedTime`.
4. **Treks = PPTX sin cotizador.** Inca Trail / Salkantay / Lares / Jungle / Choquequirao no tienen xlsx en esta carpeta. Precio web de treks NO se puede reconstruir desde aquí.
5. **Precio web EN > precio TURISTICO doble del cotizador** en casi todos los circuitos. El scrape WP no es la pestaña TURISTICO cruda: o es otra categoría, o tiene mark-up extra, o el cotizador tiene tarifas hotel **desactualizadas** (mismo número de hotel en ECONÓMICO y LUJO en varios files).
6. **Day tours Cusco: decks 2024 en EN/ES vs 2026 en PT.** Riesgo de vender un year-old deck en inglés/español.
7. **IT no está.** Cualquier paridad 4-idiomas hay que armarla aparte.

## Próximo uso (web)

No aplicar `precios:apply` a ciegas. Primero: Ricardo/Cristina confirman si el `FINAL` doble TURISTICO es el precio público 2026. Luego mapear slug → categoría publicada (hoy la web EN muestra un solo `priceFrom`).

Informe de gaps: `informes/GAPS-WEB-WP.md`.


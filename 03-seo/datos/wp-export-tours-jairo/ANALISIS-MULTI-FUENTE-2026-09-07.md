# Análisis multi-fuente — Lote 18 tours Jairo

**Fecha:** 7 sep 2026  
**Fuentes (Service Account):** GA4 `368486554` · GSC EN `www.perugrandtravel.com` · Sheet OTAS · packs Drupal  
**Periodo:** GA4 11 ago–7 sep (28d) · GSC ~28d (lag 3 días)  
**Exports:** `03-seo/datos/ga4-export-2026-09-07/` · `gsc-export-2026-09-07/` · `04-producto/datos/precios-otas/precios-otas-2026-09-07.csv`

---

## 1. Hallazgo ejecutivo

1. El CSV del **25 ago (Sheet) inflaba** impresiones por URL (p. ej. Salkantay 4D 3 259). Con GSC API fresco, esas URLs de tour tienen **casi 0 clics** y pocas impr. **No uses el Sheet 25 ago como ranking de KEEP.**
2. El tráfico orgánico EN **no vive en tus fichas de tour**: vive en **`/`**, blogs y hubs (`/machu-picchu-packages/` 3 564 impr, `/packages/` 1 791). Sitewide: **186 clics / 67 522 impr** (28d) — CTR global bajo; tours del lote ≈ **0 clics GSC**.
3. En **GA4**, tus mejores landings del lote son: **Salkantay 5D (26 ses)** · **Challenge 8D (10)** · Incredible/Express/Wonder (~5). El resto ≤4.
4. La **demanda por keyword** (tema) sí existe, pero la **capturan blogs u otras URLs**, no tu product page.
5. **OTAS** solo tiene ~10 day tours: **Humantay** y **Maras** están en tu lote (precio comercial real). El resto de multi-día no está en ese sheet.
6. `whatsapp_click` = **16** en 28d (todo el sitio) — señal de conversión aún débil para rankear tours.

---

## 2. KEEP revisado (9) — con datos SA

| Prioridad | Tour | Por qué (dato) | Estrategia SEO/contenido |
|-----------|------|----------------|--------------------------|
| **1** | **Salkantay SKY 5D** | Mejor GA4 del lote (26 ses); queries “sky camp / salkantaypampa” cerca pos 2–3 | Title/H1 con *Salkantay Sky Camp 5 days*; FAQ packing + cost; internal links desde blogs Salkantay |
| **2** | **Humantay Lake** | Tema ~154 impr; blog roba (`/blog/laguna-humantay-cusco/`); OTAS $90 | Canibalización: tour debe ganar a blog en “humantay lake tour from cusco”; alt/GEO; CTA WA |
| **3** | **Maras / Moray / Salineras** | OTAS exacto; página tour ya lidera el tema (27 impr) | Empujar “maras moray salt mines tour”; pos query basura `salinerasfromcusco` → title limpio |
| **4** | **Challenge 8D** | #2 GA4 (10 ses) pese a casi 0 GSC | Intent “grand peru” noise; reforzar *8 day Machu Picchu itinerary*; schema Trip |
| **5** | **Sacred Valley + Short Inca 3D** | Tema Short Inca ~136 impr; ganan **blog** + `/tour/short-inca-trail-2d/` | Diferenciar 3D vs 2D; no pelear misma keyword; target “sacred valley and short inca trail” |
| **6** | **Choquequirao 5D** | Tema ~227 impr (alto); tour solo 20 — blog se come el tema | O reclamar con title/meta + links blog→tour, o aparcar tour y SEO al blog (decidir 1 URL) |
| **7** | **Incredible MP 2D** | 5 ses GA4; demanda MP va a hub `/machu-picchu-packages/` | Link hub→tour; keyword “2 days machu picchu from cusco” |
| **8** | **Salkantay SKY 4D** | Sheet viejo #1; fresco casi muerto (1 impr / 1 ses) | Mantener solo como hermano del 5D (comparación 4 vs 5); no priorizar igual |
| **9** | **MP Express 3D** *o* **Moderate 4D** | Ambos flojos en GSC; ~3–5 ses | Elegir **uno** de la familia MP mid; el otro aparcar |

### Sale del KEEP anterior

| Tour | Motivo |
|------|--------|
| **Q’eswachaka** | Tema ~5 impr — no hay demanda medible |
| **Planetarium** | ~10 impr; 0 ses GA4 |
| **Moderate** (si eliges Express) o viceversa | No duplicar familia MP |

### Siguen aparcados

Wonder 13D · Deluxe Casa/Inkaterra · Spectacular · South Valley · Corpus (estacional) · el MP mid no elegido.

---

## 3. Insights de estrategia (más allá del lote)

| Insight | Acción |
|---------|--------|
| Hubs > productos | Pedir a Einel/Lizet: CTAs desde `/packages` y `/machu-picchu-packages` a tus KEEP |
| Blogs canibalizan tours | Mapa 301/rel: Humantay blog → tour; Choque blog → tour; Short Inca blog → URL canónica (2D o 3D) |
| 0 clics en tours | KPI “tráfico” en 30 días = **sesiones GA4 + impr tema**, no pos media Sheet |
| OTAS incompleto | Solo day tours; no usar OTAS para priorizar multi-día |
| WA 16 eventos | Medir landings KEEP 14 días tras CTA claro |

---

## 4. Contenido por tour KEEP (prioridad copy)

### Salkantay 5D
- Primary: `salkantay sky camp 5 days` / `salkantay trek 5 days sky`
- Bloques: Sky Camp vs classic · packing · altitude · 4D vs 5D table
- Internal: desde `/salkantay-treks/` y blogs packing/best time

### Humantay
- Primary: `humantay lake tour from cusco` (pos ~45 hoy en tour)
- Arreglar canibalización blog ES/EN
- Badges: altitude, hike hours, pickup time (ya en pack)

### Maras
- Primary: `maras moray salt mines tour`
- Incluye/excluye alineado a OTAS (entradas S/ aparte — transparencia = trust)

### Challenge 8D
- Primary: `8 day machu picchu itinerary` / `machu picchu 8 days`
- Overview limpia sin CSS; itinerario scannable (ya largo)

### Sacred Valley + Short IT
- Primary distinta de Short 2D: enfatizar **Sacred Valley day + Short Inca**
- Tabla vs `/tour/short-inca-trail-2d/`

### Choquequirao
- Decisión de negocio: **1 URL canónica** (tour vs blog). Si tour KEEP → blog con link “Book the 5-day trek” + meta del tour más comercial que “cost/how to”

---

## 5. Próximos pasos

1. Congelar KEEP de esta tabla (confirmar #9 Express vs Moderate; Choque tour vs blog).  
2. Re-pegar `.ck.html` solo en KEEP (quitar CSS inline).  
3. En www (cuando toque): titles/metas + enlaces hub/blog → tour.  
4. Re-sync GA4/GSC en 14 días y comparar sesiones KEEP.

---

*Afirmar solo lo medido en exports 7 sep 2026. Sheet 25 ago = baseline histórico sospechoso; no usarlo para triage.*

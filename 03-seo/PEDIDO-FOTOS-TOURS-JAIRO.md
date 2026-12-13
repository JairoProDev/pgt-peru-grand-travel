# Pedido de fotos — tours Jairo → `Media_Web-PGT`

**Para:** Lidia / video / guías / Ricardo (spec)  
**De:** Jairo (SEO)  
**Sheet equipo:** https://docs.google.com/spreadsheets/d/1ivAXX0Tgq-8MoH-1vgGvW9ElzpsCrb84i54IwPawrX4/edit  
**Dónde dejarlas:** `Z:\Marketing\Media_Web-PGT\tour\Jairo_*`  
**Qué hace Jairo:** comprimir si hace falta + subir a Drupal (hero + slider)  
**Actualizado:** 11 sep 2026 — **12 principals** + spec vs propuesta Ricardo

---

## 1. Spec: respuesta a Ricardo (1500×600 / 900×600)

### Verificado en prod (11 sep) — Sacred Valley

URL: https://www.perugrandtravel.com/sacred-valley-of-the-incas-tour/  
Drupal 11 + módulo `gallery_engine`. Ricardo ya subió WebP **1500×600** (ej. `ollantaytambo-fortress-…webp` ≈178 KB).

| Qué mide | Resultado |
|----------|-----------|
| Archivo original subido | **1500×600** WebP |
| Style `gallery_engine_zoom` (imagen grande) | **1500×600** (mismo ratio) |
| Style `thumbnail` (columna derecha) | **100×40** → CSS lo estira → **thumbs borrosos** |
| ¿WebP acepta Drupal prod? | **Sí** (carpeta `files/2026-09/…webp`) |

Eso explica la UI de la captura: banner ancho + 4 thumbs a la derecha. El **1500×600 cuadra con el theme**. El **900×600 no lo está usando** el style actual; el thumb roto es el default Drupal 100×40.

### ¿Thumbnails aparte?

**No pedirle a Lidia un segundo archivo.** Drupal debe generar el thumb con un **image style** (~900×600 o el alto de la columna). Hoy ese style está mal → pedirle a Ricardo/Einel arreglar `thumbnail` o crear `gallery_engine_thumb`, no que Lidia corte 900×600 a mano.

### ¿1500×600 es adecuado?

**Para esta galería Drupal (`gallery_engine`), sí — es el tamaño de diseño.**  
Trade-off SEO/UX: ratio 2,5:1 es muy panorámico (pierde cielo/pies). Aceptable si el layout ya está así en www. Ideal a futuro: maestro más alto y que el style recorte al centro; hoy el equipo ya entrega al píxel del banner.

### Mensaje corto para Ricardo + Lidia (copiar)

> Lidia: 1 archivo por escena en **WebP 1500×600** (como Sacred Valley). **No** hagas thumb 900×600 a mano.  
> Ricardo/Einel: el style `thumbnail` está sacando **100×40** y se ve borroso en la columna; hay que subirlo a ~900×600 (o el alto real del thumb).  
> Jairo: sube a Media + galería del tour; Drupal genera zoom/thumb.

---

## 2. ¿JPG o WebP?

**En www Drupal (prod) WebP ya funciona** — Ricardo subió `.webp` a `sites/default/files/2026-09/` y se sirven bien.

| Canal | Formato | Nota |
|-------|---------|------|
| **Prod hoy (gallery_engine)** | **WebP 1500×600** | Seguir el flujo de Ricardo/Lidia |
| Staging antiguo / scripts lote | JPEG q82 | Por si algún entorno aún bloquea WebP |
| Card listado / OG | Style Drupal o JPG 1200×630 | No es trabajo de Lidia por foto |

**Conclusión:** para este sitio, **WebP está bien**. No hace falta convertir a JPG si el upload acepta WebP (como Sacred Valley).

### Cómo se “comprime”

1. Lidia exporta WebP ~1500×600 (ya lo está haciendo).  
2. Drupal genera `gallery_engine_zoom` + `thumbnail` al guardar.  
3. **Arreglar** el style `thumbnail` (hoy 100×40).  
4. Scripts `media:fix` / `optimize-tour-images.mjs` = plan B si hace falta lote JPEG; no son obligatorios si el flujo WebP prod ya corre.

---

## 3. Reglas para Lidia (alineado a prod)

1. **WebP 1500×600** por escena (igual que Ricardo en Sacred Valley).  
2. **No** generar thumb 900×600 a mano — lo hace Drupal (cuando arreglen el style).  
3. Sin texto, logo OTA, collage.  
4. Casi sin hoteles (salvo Deluxe: máx. 1–2).  
5. **6 fotos por tour** = 1 hero + 5 galería (o las que pidan en el Sheet).  
6. Nombre kebab con slug + hint.  
7. Carpeta: `Media_Web-PGT/tour/Jairo_XX__{nombre}/` **y/o** subir directo al tour en Drupal.

---

## 4. Los 12 principals — qué pedir

Fuente: TABLA FINAL (Encargado Jairo, Que_es=PRINCIPAL).  
P0 = pedir ya · P1 = después · HOLD = bajo esfuerzo · NO = no pedir.

### P0 — ya

#### 1) Salkantay SKY 5D — `the-classic-salkantay-trek-5d`

| # | Archivo | Descripción |
|---|---------|-------------|
| H | `…-hero.jpg` | Nevado Salkantay / valle Soraypampa; montaña dominante |
| 1 | `…-gallery-01-humantay-lake.jpg` | Laguna Humantay turquesa |
| 2 | `…-gallery-02-salkantay-pass.jpg` | Abra Salkantay ~4600 m |
| 3 | `…-gallery-03-camp-soraypampa.jpg` | Campamento / carpas (no hotel) |
| 4 | `…-gallery-04-cloud-forest.jpg` | Bosque de nubes → Santa Teresa |
| 5 | `…-gallery-05-machu-picchu.jpg` | MP final (distinto del hero) |

#### 2) Challenge 8D — `machu-picchu-challenge-8d`

| # | Archivo | Descripción |
|---|---------|-------------|
| H | `…-hero.jpg` | MP nítido **o** Humantay (una escena) |
| 1 | `…-gallery-01-cusco-plaza.jpg` | Plaza / casco Cusco |
| 2 | `…-gallery-02-sacred-valley.jpg` | Valle Sagrado (Pisac u Ollanta) |
| 3 | `…-gallery-03-humantay-or-rainbow.jpg` | Humantay o Rainbow/Maras (si hero no es eso) |
| 4 | `…-gallery-04-train-canyon.jpg` | Tren o cañón / hidro |
| 5 | `…-gallery-05-machu-picchu.jpg` | Citadel distinto al hero |

**Evitar:** galería de hoteles Aguas Calientes.

#### 3) Maras / Moray / Salineras — `maras-moray-and-the-salineras-full-day`

| # | Archivo | Descripción |
|---|---------|-------------|
| H | `…-hero.jpg` | Salineras terrazas, vista amplia |
| 1 | `…-gallery-01-moray-circles.jpg` | Moray círculos |
| 2 | `…-gallery-02-salt-pools.jpg` | Detalle pozas de sal |
| 3 | `…-gallery-03-maras-village.jpg` | Pueblo / vista valle |
| 4 | `…-gallery-04-moray-path.jpg` | Gente en Moray |
| 5 | `…-gallery-05-valley-context.jpg` | Contexto valle / Chinchero |

#### 4) Moderate 4D — `machu-picchu-moderate-4d`

| # | Archivo | Descripción |
|---|---------|-------------|
| H | `…-hero.jpg` | Machu Picchu clásico |
| 1 | `…-gallery-01-cusco.jpg` | Cusco ciudad |
| 2 | `…-gallery-02-sacred-valley.jpg` | Valle Sagrado |
| 3 | `…-gallery-03-ollantaytambo.jpg` | Ollantaytambo |
| 4 | `…-gallery-04-aguas-calientes.jpg` | Pueblo/río (no lobby) |
| 5 | `…-gallery-05-machu-picchu-detail.jpg` | Detalle MP ≠ hero |

---

### P1 — después de P0

#### 5) Salkantay SKY 4D — `salkantay-trek-4-days`

Mismos tipos de escena que 5D pero **archivos distintos** (no copiar las 6 del 5D).  
Hero Salkantay · Humantay · abra · trekkers · Santa Teresa/hidro · MP.

#### 6) Spectacular Cusco 7D — `spectacular-cusco-7-days`

Hero una escena fuerte (no collage) · Cusco · Valle · Maras/Moray · Humantay **o** Rainbow · MP.

---

### HOLD — 6 fotos solo si sobra tiempo / producto sigue vivo

#### 7) Andean Wedding — `andean-wedding-full-day`

| # | Descripción |
|---|-------------|
| H | Ceremonia andina + paisaje |
| 1–2 | Ritual / ofrenda / pareja (con permiso) |
| 3–5 | Paisaje ceremonial / ruinas / valle |

#### 8) Corpus Christi 4D — `cusco-corpus-christi`

| # | Descripción |
|---|-------------|
| H | Procesión Plaza de Armas (andas) |
| 1–2 | Detalle trajes / andas |
| 3–5 | Cusco + 1 escena Valle o MP si el paquete lo incluye |

*Estacional: priorizar archivo de junio.*

#### 9) Choquequirao 5D — `choquequirao-trek-5d`

| # | Descripción |
|---|-------------|
| H | Ruinas Choquequirao |
| 1 | Cañón Apurímac |
| 2 | Trek / sendero |
| 3 | Campamento |
| 4–5 | Detalle andenes / vista |

*SEO HOLD hasta canónica tour vs blog — igual conviene banco limpio.*

#### 10) Q’eswachaka FD — `qeswachaka-bridge-full-day`

| # | Descripción |
|---|-------------|
| H | Puente colgante Q’eswachaka |
| 1 | Gente cruzando |
| 2 | Valle / río |
| 3–5 | Comunidad / tejido / panorama |

*No P0 SEO EN; útil si mantienen producto ES/BR.*

#### 11) Grand Deluxe Luxury Collection 5D — `grand-deluxe-cusco-machu-picchu-by-luxury-collection-hotels-5-days`

| # | Descripción |
|---|-------------|
| H | Machu Picchu (lujo = mismo landscape premium) |
| 1 | Valle Sagrado |
| 2 | Tren / llegada |
| 3–4 | Hotel lujo (máx. 2) |
| 5 | Detalle suite o desayuno terraza |

#### 12) Tour South Valley — `tour-south-valley-cusco`

| Estado | Pedido |
|--------|--------|
| **Candidato eliminar** | **No pedir** salvo Ops confirme KEEP |
| Si confirman KEEP | Tipón · Pikillaqta · Andahuaylillas · paisaje valle sur · detalle fuente Tipón · hero Tipón |

**Planetarium:** no pedir (ELIMINAR → 301 City Tour).

---

## 5. Resumen cantidades

| Prioridad | Tours | Fotos (6 c/u) |
|-----------|-------|----------------|
| P0 | 4 | 24 |
| P1 | 2 | 12 |
| HOLD | 5 (sin South Valley) | 30 |
| NO | South Valley + Planetarium | 0 |
| **Total útil** | **11** | **66** |

Los **12 principals** del Sheet incluyen South Valley: para media = **11 con pedido activo** + 1 en pausa.

---

## 6. Checklist al recibir (Jairo)

- [ ] Maestro ≥1600 de ancho (no hace falta 1500×600 exacto)  
- [ ] Hay `*-hero*`  
- [ ] No son 5 hoteles  
- [ ] Nombre con slug  
- [ ] Si viene WebP → `media:fix --preset=drupal` → JPEG  
- [ ] Drupal: hero → `field_anymerce_media` · resto → `field_prod_slid_med` · Name/Alt/Title  

Manual largo: `03-seo/guias/MANUAL-MEDIOS-SEO-GEO.md`  
CSV: `03-seo/datos/PEDIDO-FOTOS-TOURS-JAIRO.csv`

# Migración tours WP → Drupal — guía paso a paso (Jairo)

**Para qué sirve:** copiar cada tour tal cual está en WP, sin optimizar aún.  
**Blogs:** Einel hará JSON API — **no los toques ahora**.  
**Staging:** http://147.135.114.64/  
**Actualizado:** 2 sep 2026

---

## 0. Lo que ya tienes listo (no empieces desde cero)

| Qué | Dónde |
|---|---|
| Mapa del formulario Drupal (capturas) | `10-aprendizaje/drupal/12-TOUR-PRODUCT-FORM-MAPA-COMPLETO.md` |
| HTML listo para pegar (18 tours) | `03-seo/datos/wp-export-tours-jairo/{slug}/drupal-paste/` |
| Ficha rápida por tour (title, alias, precio, imágenes) | `03-seo/datos/wp-export-tours-jairo/{slug}.md` o `{slug}.json` |
| SEO title + meta (clipboard) | `03-seo/datos/drupal-tour-seo-clipboard/TOURS-SEO-CLIPBOARD.md` |
| Seguimiento estado | `03-seo/datos/drupal-sprint-jairo-2026-09-01/jairo-migracion-maestro.csv` |
| Tiempo estimado | ~50 min el 1.º tour · ~35 min los otros 17 |

**Regla de oro SEO:** la URL en producción debe ser **`/tour/{slug}/`** — la misma que WP. Si Drupal solo te da `/product/9`, guarda el tour igual y anótalo en el CSV para Einel (Pathauto + 301).

---

## 1. Antes de abrir el primer tour

### 1.1 Abre 4 cosas en pantalla

1. **Drupal admin** → http://147.135.114.64/admin/anymerce/products  
   (NO uses `/admin/commerce/products` — da 404)
2. **WP live** del tour → `https://www.perugrandtravel.com/tour/{slug}/`
3. **Carpeta del tour en el repo** → `03-seo/datos/wp-export-tours-jairo/{slug}/`
4. **CSV maestro** → `jairo-migracion-maestro.csv` (para marcar `estado_drupal`)

### 1.2 Rutas que usarás en cada tour

| Acción | URL |
|---|---|
| Lista products | http://147.135.114.64/admin/anymerce/products |
| Crear tour nuevo | http://147.135.114.64/admin/anymerce/products/add/default |
| Biblioteca imágenes | http://147.135.114.64/admin/content/media |

---

## 2. Flujo completo por tour (~35 min)

Usa **Salkantay 5D** como piloto: slug `the-classic-salkantay-trek-5d`.

### Paso A — ¿Existe ya en Drupal?

1. En **Products**, busca por título (ej. "Salkantay").
2. **Si existe** un product parecido pero con URL `/product/N` → **edítalo** (no dupliques).
3. **Si no existe** → **Add product** → tipo `default`.

---

### Paso B — Tab **Content**

Abre `{slug}/drupal-paste/LEER-PRIMERO.md` — ahí está el orden exacto.

| Orden | Archivo local | Campo Drupal | Cómo pegar |
|---|---|---|---|
| 1 | `00-description.html` | **Description** | CKEditor → botón **Source** `</>` → pegar todo → Save source |
| 2 | `01-tab-itinerary.html` | **Tabs** → Add tab | Tab label: `Itinerary` → Source → pegar HTML |
| 3 | `02-tab-includes-all.html` | **Tabs** → Add tab | Tab label: `Includes` |
| 4 | `03-tab-pricing.html` | **Tabs** → Add tab | Tab label: `Pricing` |

**Product title:** copia de `{slug}.md` fila **Product title** (o del JSON campo `title`).

Ejemplo Salkantay:
```
Product title → Salkantay SKY Trek 5 days
```

**Tabs opcionales** (si prefieres separar como en WP):
- `02a-included-only.html` → tab `Included`
- `02b-not-included.html` → tab `Not included`
- `02c-what-to-bring.html` → tab `What to Bring`

**Si falta HTML en la carpeta:** abre WP admin → Tours → Edit → copia el HTML de la pestaña Tourmaster y pégalo igual (Source).

---

### Paso C — Tab **Price and sales**

Datos en `{slug}.md` o `{slug}.json`:

| Campo Drupal | De dónde | Ejemplo Salkantay |
|---|---|---|
| **Price** | `price_from_usd` en JSON | `699` |
| **Currency code** | siempre | `USD` |
| **SKU** | slug o fila SKU en `.md` | `the-classic-salkantay-trek-5d` |
| **Compare-at price** | WP si hay precio tachado | vacío si no hay |
| **Price note** | WP si dice "per person" | ej. `per person` |
| **Requires shipping** | tours | desmarcar |

**Importante:** el precio de la **tab Pricing** (HTML) puede ser tabla por hotel — el campo **Price** es el "from" que sale en la card.

---

### Paso D — Tab **Classification and details**

Compara WP live con Drupal:

| Campo Drupal | De dónde en WP |
|---|---|
| Destino (Peru, Cusco, Machu Picchu…) | categorías del tour en WP |
| Trek / Packages / Day Tours | etiquetas WP |
| Best Seller / Featured | flags si los ves en WP |
| Trip details (duración, dificultad, grupo) | bloque "Tour details" en ficha WP |

No crees taxonomías nuevas — usa las que ya existen en staging. Si dudas, déjalo y anota en CSV.

---

### Paso E — Tab **Media and links**

Imágenes listadas en `{slug}.md` sección **Imágenes detectadas** o `gallery_images` en JSON.

1. Ve a http://147.135.114.64/admin/content/media
2. **Add media** → sube la imagen hero (primera URL que no sea favicon/logo)
3. Asigna en **Product images**
4. Repite para 2–4 fotos de galería (no subas favicons ni logos)

**Atajo:** si Einel dejó carpeta de assets en Drive/descargas, usa esos archivos en lugar de descargar de WP.

URLs Salkantay hero:
```
https://www.perugrandtravel.com/wp-content/uploads/2023/03/salkantay-soraypampa-5d-trek.webp
```

---

### Paso F — Sidebar derecho (SEO — tu parte crítica)

Expande **Meta tags → Basic tags**.

Abre `TOURS-SEO-CLIPBOARD.md`, busca el tour por slug, copia:

| Campo Metatag | Pegar |
|---|---|
| **Page title** | bloque "Page title" del clipboard (sin corchetes token) |
| **Description** | bloque "Description" del clipboard |

**NO dejes** el default:
```
[anymerce_product:title] | [site:name]
[anymerce_product:field_anymerce_description]
```

**Canonical URL:** déjalo en `[anymerce_product:url]` **solo si** el alias ya es `/tour/{slug}/`. Si sigue en `/product/N`, anota en CSV — Einel debe arreglar Pathauto antes del cutover.

---

### Paso G — Sidebar **URL alias**

| Control | Valor |
|---|---|
| **Generate automatic URL alias** | ✓ si Pathauto funciona |
| **URL alias** | `/tour/{slug}/` ← copia de `{slug}.md` |

Ejemplo:
```
/tour/the-classic-salkantay-trek-5d/
```

---

### Paso H — **Sale settings**

- **Active product** ✓ = publicado

---

### Paso I — Guardar y QA (5 min)

1. Clic **Save**
2. Clic **View** (vista pública en staging)
3. Checklist:

```
[ ] HTTP 200 (no 404)
[ ] Pestaña del navegador = Page title que pegaste
[ ] View source → <meta name="description" content="..."> correcto
[ ] URL staging = /tour/{slug}/  (si sale /product/N → anotar)
[ ] Precio card ≈ precio WP (± revisar con Ricardo si difiere)
[ ] Itinerario visible en tab Itinerary
[ ] Includes y Pricing tienen contenido
[ ] Imagen hero carga
```

4. En `jairo-migracion-maestro.csv` → columna `estado_drupal`:
   - `seo_ok` si title, meta y alias correctos
   - `pendiente_alias` si content ok pero URL mala
   - `pendiente` si no empezaste

---

## 3. Diagrama del flujo (referencia rápida)

```
WP live (/tour/slug/)          Repo local                    Drupal Product
─────────────────────          ──────────                    ──────────────
Título visible        ───────►  {slug}.md → Product title  ─► Tab Content
Overview/resumen      ───────►  00-description.html        ─► Description
Tab Itinerary         ───────►  01-tab-itinerary.html      ─► Tab "Itinerary"
Tab Includes          ───────►  02-tab-includes-all.html   ─► Tab "Includes"
Tab Pricing           ───────►  03-tab-pricing.html        ─► Tab "Pricing"
Precio "from"         ───────►  {slug}.json price_from_usd ─► Tab Price
Categorías            ───────►  WP live (ojos)             ─► Tab Classification
Galería fotos         ───────►  {slug}.md imágenes       ─► Tab Media
Yoast/Rank Math title ───────►  TOURS-SEO-CLIPBOARD.md     ─► Sidebar Metatag
URL                   ───────►  /tour/{slug}/              ─► Sidebar URL alias
```

---

## 4. Orden recomendado (18 tours)

Haz el **piloto** primero; el resto es repetir el mismo flujo.

### P0 — Piloto + alto tráfico Ads/GSC

| # | Slug | Por qué primero |
|---|---|---|
| 1 | `the-classic-salkantay-trek-5d` | Aprendes el formulario + POC Next.js |
| 2 | `choquequirao-trek-5d` | Keyword en cuenta Ads |
| 3 | `incredible-machu-picchu-2d` | Machu Picchu core |
| 4 | `salkantay-trek-4-days` | Variante Salkantay |
| 5 | `sacred-valley-short-inca-trail-3d` | Inca Trail |

### P1 — Resto del bloque (orden libre)

| Slug |
|---|
| `maras-moray-and-the-salineras-full-day` |
| `qeswachaka-bridge-full-day` |
| `humantay-lake-full-day` |
| `tour-south-valley-cusco` |
| `machu-picchu-express-3d` |
| `machu-picchu-moderate-4d` |
| `machu-picchu-challenge-8d` |
| `spectacular-cusco-7-days` |
| `grand-deluxe-cusco-machu-picchu-by-inkaterra-hotels-5-days` |
| `grand-deluxe-cusco-machu-picchu-by-casa-andina-hotels-5-days` |
| `wonder-of-peru-coast-andes-and-rainforest-13d` |
| `cusco-planetarium` |
| `cusco-corpus-christi` |

Lista completa con URLs en `jairo-migracion-maestro.csv` (filtrar `tipo=tour`).

---

## 5. Qué NO hacer (ahora)

| No | Por qué |
|---|---|
| Migrar blogs | Einel → JSON API |
| Reescribir textos / optimizar SEO extra | Fase 1 = paridad; optimizas después |
| Crear taxonomías nuevas | Riesgo de inconsistencia — Einel |
| Tocar bloques globales (header, footer, WA) | Einel |
| Cambiar Pathauto / redirects | Einel — tú solo anotas en CSV |
| Duplicar tour si ya existe product parecido | Edita el existente |

---

## 6. Problemas frecuentes

| Problema | Qué hacer |
|---|---|
| URL sale `/product/9` | Guarda content + SEO; CSV `pendiente_alias`; avisa Einel |
| CKEditor rompe el HTML | Pega en **Source**, no en visual |
| Precio card ≠ precio WP | Revisa tab Price **y** tab Pricing HTML; valida con Ricardo |
| Falta tab en export | WP admin → Tour Edit → copiar manual |
| Imagen no sube | Descarga de URL en `.md`; sube en Media |
| Botón "Add to cart" en vez de WA | Ignora por ahora — bloque global lo hará Einel |

---

## 7. Mensaje corto para Einel (WhatsApp)

Copia cuando termines el piloto Salkantay:

> Terminé piloto Salkantay 5D en staging. Meta title/desc pegados. Alias objetivo `/tour/the-classic-salkantay-trek-5d/` — confirma si Pathauto ya lo genera o sigo viendo `/product/N`. ¿Edito products existentes o creo nuevos por slug WP?

---

## 8. Meta del bloque

| Métrica | Valor |
|---|---|
| Tours en tu bloque | 18 |
| Tiempo 1.º tour | ~50 min |
| Tiempo resto | ~35 min c/u |
| Total tours | ~10–11 h útiles |
| Blogs | 115 — **después** (JSON API Einel) |

---

## 9. Archivos relacionados

- Mapa formulario: `10-aprendizaje/drupal/12-TOUR-PRODUCT-FORM-MAPA-COMPLETO.md`
- Checklist SEO campo a campo: `03-seo/guias/MIGRACION-SEO-CAMPO-A-CAMPO.md`
- Sprint diario: `03-seo/guias/DRUPAL-SPRINT-JAIRO-HOY.md`
- Esquema maestro: `08-investigacion/ESQUEMA-MIGRACION-MAESTRO.md`

# Tour migration master — esquema de datos (v3)

**Objetivo:** un solo `drupal-pack.json` por tour con **todo** lo que Drupal necesita, antes de abrir el formulario.

**Generador:** `python3 03-seo/scripts/build-tour-migration-master.py`  
**Inventario:** `03-seo/datos/wp-export-tours-jairo/MIGRATION-MASTER-INVENTORY.csv`  
**Salida por tour:** `{slug}/drupal-pack.json` + `{slug}/assets/` + `{slug}/MIGRATION-README.md`

---

## Fuentes (prioridad)

| Capa | Ruta | Qué aporta |
|---|---|---|
| **WP live** | REST + HTML público | Título, Yoast, featured, galería, días itinerario |
| **CSV Jairo** | `tours-jairo-2026-08-25.csv` | SEO title, meta, keyword, categoría WP |
| **Tabs HTML** | `{slug}/drupal-paste/` | Overview/Itinerary/Included/Pricing/What to bring |
| **Catálogo** | `catalogo-maestro/catalogo-tours.csv` | Precio web verificado, duración, GSC |
| **Modelos Drive** | `paquetes-modelo-2026/csvs/` | Precios por categoría, itinerario ops, hoteles |
| **Humantay piloto** | `product_id`, trip_details, taxonomías | Plantilla campos Drupal |

---

## Campos Drupal — mapa completo

### Content tab

| Campo | Clave pack | Fuente |
|---|---|---|
| Product title | `content.product_title` | WP H1 / title |
| Description | `content.description_html` | `drupal-paste/00-description.html` |
| Tabs (5) | `content.tabs[]` | clean HTML o raw → transform luego |

### Price and sales

| Campo | Clave | Fuente |
|---|---|---|
| Price USD | `commerce.price_usd` | catálogo → modelo → pricing tab → WP |
| Compare-at | `commerce.compare_at_usd` | WP si existe |
| SKU | `commerce.sku` | slug |
| Price note | `commerce.price_note` | "per person" / "from" |
| Active | `commerce.active` | true |

### Classification

| Campo | Clave | Fuente |
|---|---|---|
| Taxonomías | `classification.taxonomies[]` | WP cat + tags + reglas slug |
| Trip details | `classification.trip_details[]` | duración WP + inferencia |
| Rating / reviews | `classification.rating` | vacío hasta TripAdvisor |

### Media

| Campo | Clave | Fuente |
|---|---|---|
| Featured | `media.featured` | WP featured_media |
| Gallery | `media.gallery[]` | WP og:image + uploads limpios |
| Alt / title SEO | `media.*.alt`, `.title` | generado |
| Map / brochure | `media.map`, `media.brochure` | WP si existe |

### Meta tags — Basic

| Campo Drupal | Clave pack |
|---|---|
| Page title | `meta.basic.title` |
| Description | `meta.basic.description` |
| Abstract | `meta.basic.abstract` (= description corta 160c) |
| Keywords | `meta.basic.keywords` |

### Meta tags — Advanced (GEO + robots)

| Campo | Clave | Default |
|---|---|---|
| Geographical region | `meta.advanced.geo_region` | `PE` o `PE-CUS` |
| Geographical place name | `meta.advanced.geo_placename` | inferido por tour |
| Geographical position | `meta.advanced.geo_position` | `lat;lon` WGS84 |
| ICBM | `meta.advanced.icbm` | `lat, lon` |
| Canonical URL | `meta.advanced.canonical` | `[anymerce_product:url]` |
| Robots index/follow | `meta.advanced.robots` | index, follow |
| Max snippet | `meta.advanced.max_snippet` | `-1` (unlimited) |
| Max video preview | `meta.advanced.max_video_preview` | `-1` |
| Max image preview | `meta.advanced.max_image_preview` | `large` |

### URL alias & authoring

| Campo | Clave |
|---|---|
| URL alias | `path.alias` → `/tour/{slug}/` |
| Pathauto off | `path.pathauto` → false |
| Authored by | `authoring.by` → Jairo Saul |
| Authored on | `authoring.on` → fecha migración |

---

## Readiness score (0–100)

Penalizaciones automáticas:

- Tab vacío (−5 c/u)
- Sin imagen local (−3 c/u faltante)
- Precio no verificado (−10)
- Sin modelo Drive (−5, solo multi-day)
- Sin clean HTML v2 (−5)
- Drupal pendiente (0 si seo_ok)

---

## Próximo paso tras generar pack

```bash
# Regenerar todo (fetch WP + inventario)
python3 03-seo/scripts/build-tour-migration-master.py

# + descargar imágenes
python3 03-seo/scripts/build-tour-migration-master.py --download-images

# Un tour
python3 03-seo/scripts/build-tour-migration-master.py --slug=choquequirao-trek-5d --download-images

# Import Drupal (cuando pack listo)
node 03-seo/scripts/import-tour-to-drupal.mjs --slug=choquequirao-trek-5d
```

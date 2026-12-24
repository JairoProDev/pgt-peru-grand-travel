# import-tour-to-drupal.mjs

Automatiza el alta/edición de Products (anymerce) en staging Drupal usando el pack local de tours Jairo.

## Piloto OK (2 sep 2026)

| Campo | Humantay Lake |
|---|---|
| Product | `#57` |
| Público | http://147.135.114.64/tour/humantay-lake-full-day |
| Title SEO | `Humantay Lake Full-Day Tour from Cusco` |
| Meta | OK |
| Alias | `/tour/humantay-lake-full-day` (no `/product/N`) |
| Precio | **US$ 90** (WP live; el scrape JSON tenía 299 mal) |
| Tabs | Overview · Itinerary · Included · Pricing · What to Bring |
| Galería | 5 webp (hero + laguna + lake + 1-day + lake-humantay); faltan ~3 WP en librería (tour/Hike/cusco) |

## Setup (una vez)

```bash
cd ~/proyectos/pgt
npm init -y   # si no hay package.json
npm i -D playwright
npx playwright install chromium
```

## Auth

Username exacto en staging: **`Jairo saul`** (s minúscula).  
Login pide **CAPTCHA math** (`6 + 4 =`) — el script lo resuelve solo.

```bash
export DRUPAL_USER='Jairo saul'
export DRUPAL_PASS='tu_pass'
node 03-seo/scripts/import-tour-to-drupal.mjs --slug=humantay-lake-full-day
# guarda cookies en .secrets/drupal-storage.json (no git)
```

Nota: staging muestra **Access denied** (no redirige a `/user/login`) si no hay sesión — el script detecta eso.

## Uso

```bash
# Un tour (edita si existe por título / product_id)
node 03-seo/scripts/import-tour-to-drupal.mjs --slug=choquequirao-trek-5d --headed

# Crear si no existe
node 03-seo/scripts/import-tour-to-drupal.mjs --slug=cusco-planetarium --create

# Ver qué haría sin guardar
node 03-seo/scripts/import-tour-to-drupal.mjs --all --dry-run
```

## Qué llena (v2 — sep 2026)

- Lee **`{slug}/drupal-pack.json`** (fuente maestra) + **`drupal-paste/clean/`** HTML v4
- Product title, Description, **5 tabs** (Overview → What to Bring)
- Price, SKU, price note
- Metatag: title, description, abstract, keywords
- Metatag advanced: **GEO region/placename/position, ICBM**, canonical, robots, max snippet/preview
- URL alias `/tour/{slug}`
- Taxonomías + trip details
- Intento upload media desde `{slug}/assets/` (si hay input file en form)

## Generar HTML limpio (antes de importar)

```bash
python3 03-seo/scripts/build-tour-migration-master.py
python3 03-seo/scripts/build-tour-clean-html.py
python3 03-seo/scripts/build-tour-clean-html.py --download-images  # imágenes faltantes
```

## Qué NO hace aún

- Media library vía modal Drupal (subir manual o credenciales + headed)
- Blogs (Einel JSON:API)

## Selectores clave (staging)

```
field_anymerce_description[0][value]
field_anymerce_price[0][value]
field_anymerce_sku[0][value]
field_prod_meta_tags[0][basic][title|description|keywords]
path[0][alias]
field_prod_tabs_parr[N][subform][field_pt_prod_tab_lab_txt][0][value]
field_prod_tabs_parr[N][subform][field_pt_prod_tab_cont_txl][0][value]
```

CKEditor 5: `editable.ckeditorInstance.setData(html)`  
Add tab AJAX: jQuery trigger en `field_prod_tabs_parr_pt_prod_tab_add_more`

# Qué hacer ahora — 11 sep 2026

**Hilación:** `mi-carrera/MAPA-TRABAJO-JAIRO.md` · checks: `mi-carrera/TAREAS-VIVAS.md`  
**Playbook PT 3 meses:** `03-seo/CHECKLIST-PT-3MESES-JAIRO.md` · baseline: `03-seo/datos/BASELINE-GSC-MES1-JAIRO.csv`

**Rol (ahora):** medio tiempo · solo tours/blogs asignados + ES (mismo Drupal). No dueño cutover. Sueldo PT aún abierto.

**Carrera:** Liquidar FT **S/ 1.750** (15 días) si falta. PT ancla **~2.000**. Guion: `07-negociacion/MENSAJES-MEDIO-TIEMPO-9SEP.md`. Tarde = ADIS/startups.

**P0 esta semana (PT):**
1. Export GSC 28d → llenar `m1_*` en `BASELINE-GSC-MES1-JAIRO.csv`
2. Drupal: 1er P0 (Challenge **o** Salkantay 5D **o** Maras) con checklist §2 del playbook
3. Confirmar si Sheet vivo / `Media_Web-PGT` = mismos 12 que TABLA FINAL

**P0 Drupal (forma):** pegar tabs **`.ck.html`** (sin CSS inline). Theme CSS = Einel.

**Drupal estado:** 18/18 HTTP 200. HTML v7 + ahora `*.ck.html`. Galería Salkantay 5D aún floja.

## Estilo (decisión GEO/SEO + Einel)

- **Producción Drupal:** HTML CK-native (`.ck.html`) — `p` / `h3` / `ul` / `table` / ✓✕ en texto.
- **Ideal:** Einel carga CSS una vez en theme → entonces `.nostyle.html` (clases `pgt-*` sin `<style>`).
- **Legacy:** `.html` con `<style>` embebido — no usar salvo demo privada.
- Badges = lista; Humantay Duration ya corregida.

## P0 — migración tours

1. Re-pegar Overview…What to Bring desde `*/drupal-paste/clean/*.ck.html` en tours KEEP.
2. Pedir a Einel (sin insistir): CSS global **o** aceptar look “tema default”.
3. Aliases `/tour/{slug}` ya OK.
4. Borrar #68 basura.
5. Corpus / precios unverified solo si el tour queda en KEEP.


### URLs (staging) — lote completo

| # | Tour | URL preferida | Nota |
|---|------|---------------|------|
| 57 | Humantay | http://147.135.114.64/tour/humantay-lake-full-day | 200 — Duration fix v7 |
| 58 | South Valley | http://147.135.114.64/tour/tour-south-valley-cusco | 200 |
| 59 | Q'eswachaka | http://147.135.114.64/tour/qeswachaka-bridge-full-day | 200 |
| 60 | Planetarium | http://147.135.114.64/tour/cusco-planetarium | 200 |
| 61 | Wonder 13D | http://147.135.114.64/tour/wonder-of-peru-coast-andes-and-rainforest-13d | 200 |
| 62 | Salkantay 4D | http://147.135.114.64/tour/salkantay-trek-4-days | 200 |
| 9 | Salkantay 5D | http://147.135.114.64/tour/the-classic-salkantay-trek-5d | 200 |
| 63 | Choquequirao | http://147.135.114.64/tour/choquequirao-trek-5d | 200 |
| 64 | Maras | http://147.135.114.64/tour/maras-moray-and-the-salineras-full-day | 200 |
| 65 | Sacred Valley + Short IT | http://147.135.114.64/tour/sacred-valley-short-inca-trail-3d | 200 |
| 66 | Incredible MP 2D | http://147.135.114.64/tour/incredible-machu-picchu-2d | 200 |
| 67 | MP Express 3D | http://147.135.114.64/tour/machu-picchu-express-3d | 200 |
| 69 | MP Moderate 4D | http://147.135.114.64/tour/machu-picchu-moderate-4d | 200 |
| 76 | MP Challenge 8D | http://147.135.114.64/tour/machu-picchu-challenge-8d | 200 — badges v7 |
| 71 | Spectacular Cusco 7D | http://147.135.114.64/tour/spectacular-cusco-7-days | 200 |
| 72 | Grand Deluxe Casa Andina | http://147.135.114.64/tour/grand-deluxe-cusco-machu-picchu-by-casa-andina-hotels-5-days | 200 |
| 73 | Grand Deluxe Inkaterra | http://147.135.114.64/tour/grand-deluxe-cusco-machu-picchu-by-inkaterra-hotels-5-days | 200 |
| 74 | Corpus Christi | http://147.135.114.64/tour/cusco-corpus-christi | 200 |

```bash
export DRUPAL_USER='Jairo saul' DRUPAL_PASS='...'
# Seguimiento live
tail -f /tmp/batch-v7-update.log
# Alias puntual
node 03-seo/scripts/import-tour-to-drupal.mjs --fix-alias --slug=choquequirao-trek-5d
# Regenerar HTML local
python3 03-seo/scripts/build-tour-clean-html.py --force
```

## P1 — sitio web / cutover

1. **Cruces tours** Drive ↔ slugs web
2. **GTM tag** `whatsapp_click` → GA4 — 10 min UI marketing@
3. **Validar precios** con Ricardo — sheet OTAS
4. **DNS beta** con Ricardo → QA 7 días

## P1 — cuando haya tiempo

| Tarea | Quién |
|-------|-------|
| GSC ES: invitar SA a `viajesmachupicchutours.com` | Jairo |
| Filtro tráfico interno GA4 | Jairo |
| `npm run precios:apply` tras mapeo + validación Ops | Jairo |
| Cutover prod DNS | Jairo + Ricardo |

## Referencia Google (mantenimiento)

`pgt-web/docs/GUIA-CONEXION-GOOGLE.md` — sección **INTEGRACIONES CERRADAS**

```bash
cd ~/proyectos/pgt-web && npm run verify:google && npm run sync:ga4 && npm run sync:gsc
```

## URLs

| Uso | URL |
|-----|-----|
| Demo pgt-web | https://perugrandtravel.vercel.app |
| Drupal staging | http://147.135.114.64 |

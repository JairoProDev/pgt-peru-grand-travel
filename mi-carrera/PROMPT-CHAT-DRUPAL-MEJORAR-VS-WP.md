# Prompt para otro chat — mejorar Drupal PGT vs WordPress

**Repo:** `/home/jairoprodev/proyectos/pgt` (conocimiento + scripts SEO Drupal).  
**No es** el repo `pgt-web` (Next). Ese chat debe trabajar staging Drupal + docs/scripts en `pgt`.  
**Fecha de este brief:** 4 sep 2026.  
**Quién pide:** Jairo (bloque 3 tours + bloque 4 blogs). El 5 sep el cuarteto SEO muestra estrategia; Drupal es donde Lizet / Areli / Ricardo van a lucirse. Hay que dejar el lote **mejor que WP**, no “migrado y ya”.

Copia **desde “CONTEXTO” hasta el final** al otro chat.

---

## CONTEXTO

Eres el agente de SEO técnico de Peru Grand Travel en el repo **pgt**. Einel desarrolla Drupal 11 en staging **http://147.135.114.64/** (HTTP, IP cruda). El sitio canónico en vivo sigue siendo WordPress **https://www.perugrandtravel.com** — **no toques DNS www/@**.

Clever compara 4 SEOs (Jairo, Lizet, Areli, Ricardo). Jairo no gana diciendo “yo controlo el código Next”. Gana si Drupal, que es la pista obligatoria, **no se ve peor que WP** en las URLs de su lote y si deja **sistema** (scripts, checklist, mapa 301) que los otros puedan repetir.

### Asignación Jairo (Sheet `PGT_URLs_keywords_canibalizacion_2`)

| | Bloque | URLs | Baseline 25 ago 2026 |
|---|---|---:|---|
| Tours | 3 | **18** | 18 clics · 19.734 impr · pos media 39,2 · **0 en top 10** |
| Blogs | 4 | **115** | 32 clics · 99.857 impr · **83 con 0 clics (72%)** · 10 en top 10 con ~12k impr y ~8 clics (CTR ~0,07%) |

Datos: `03-seo/BLOQUE-JAIRO.md`, `03-seo/ANALISIS-BLOQUE-JAIRO-2026-08-25.md`, CSVs en `03-seo/datos/`.

**18 tours (lote Drupal de Jairo):** Humantay Lake; South Valley; Q’eswachaka; Planetarium; Wonder of Peru 13D; Salkantay SKY 4D; Salkantay SKY 5D (`the-classic-salkantay-trek-5d`); Choquequirao 5D; Maras/Moray/Salineras; Sacred Valley + Short Inca 3D; Incredible Machu Picchu 2D; Machu Picchu Express 3D; Machu Picchu Moderate 4D; Machu Picchu Challenge 8D; Spectacular Cusco 7D; Grand Deluxe Casa Andina 5D; Grand Deluxe Inkaterra 5D; Corpus Christi 4D.

**Blogs P0 (no los 115 de un golpe):**

1. `/blog/things-to-do-in-machu-picchu` — sheet: **6.115 impr, 1 clic, CTR 0,02%, pos 5,8**. Jairo ya reescribió title/H1/meta en **WP live** el 28 ago (post 18674, Rank Math). Drupal **ya copió ese title** (`12 Things to Do in Machu Picchu (2026 Guide)`). Eso es especificación, no victoria de CTR.
2. `/blog/museums-in-machu-picchu` — 2.494 impr, pos 6,3, 1 clic. Drupal aún tiene title truncado Rank Math `… 2026 | Travel guide`.
3. `/blog/machu-picchu-circuit-3` — GSC EN 4–31 ago: **416 impr, 1 clic, pos 10,4**; query `circuit 3 machu picchu` pos 8,3 **0 clics**. Drupal title todavía WP basura: `Machu Picchu Circuit 3: quick guide for your visit | Travel guide`.

Einel **ya importó blogs** (4 sep 2026): Things MP = node 133 HTTP 200; Circuit 3 = node 251 HTTP 200. **No digas “Drupal no tiene blogs”** — eso era cierto el 29 ago y ya no.

### Auditoría Drupal 4 sep 2026 (repetir al arrancar)

Hecho con curl contra la IP:

| Señal | Hallazgo |
|---|---|
| Blogs P0 | 200 (301 de trailing slash → sin slash). Pathauto `/blog/{slug}` existe |
| Things MP title | Ya es el de Jairo (WP 28 ago) |
| Circuit 3 / Museums title | Siguen plantilla WP / Rank Math larga |
| Canonical | `http://147.135.114.64/blog/...` (IP, no www). Tour Salkantay: canonical **relativo** `/tour/the-classic-salkantay-trek-5d` |
| robots | **Sin** meta robots. `robots.txt` Drupal default: **permite indexar** la IP |
| Cache | `Cache-Control: must-revalidate, no-cache, private`. HTML blog ~210–220 KB |
| JSON-LD | **0** en blog y tour piloto |
| WhatsApp | **Sí hay** (mejoró vs 29 ago, cuando el tour era Add to cart) |
| GEO ICBM | En blogs: no |
| Related | Things MP enlaza blogs de **Lima** (Parque del Amor, Costa Verde, Circuito Mágico…) y **0** `/tour/`. Es el anti-patrón que Jairo diagnosticó en WP |
| hreflang | Tags `en/es/pt-br` pero href de alternate EN = la **IP**. No hay paridad de slug en ES/PT |
| PSI Salkantay 28 ago | WP 55 / LCP 6,8s · Drupal `/product/9` **13 / LCP 18,2s** · Next 100 / 1,4s. Re-medir ahora que la URL es `/tour/{slug}` |

### Qué ya construyó Jairo (no reinventar)

- HTML v7 tours: `build-tour-clean-html.py`, packs, `import-tour-to-drupal.mjs`, `optimize-tour-images.mjs`, `check-urls.sh`
- Clipboard meta: `03-seo/datos/drupal-tour-seo-clipboard/TOURS-SEO-CLIPBOARD.md`
- Maestro: `03-seo/datos/drupal-sprint-jairo-2026-09-01/jairo-migracion-maestro.csv`
- Campo a campo: `03-seo/guias/MIGRACION-SEO-CAMPO-A-CAMPO.md`
- 301 blogs categoría: `redirects-blog-301.csv` (454 filas; 115/115 blogs tienen URL limpia vs `/blog/{cat}/{slug}/`)
- CSS `tour-maestro-styles.css` — pendiente Einel global
- Producto basura **#68** — candidato a borrar
- Flood control Media Library 300 s → batches, no pelear el UI
- Estrategia experimento: `mi-carrera/EXPERIMENTO-4-ESTRATEGIA-JAIRO.md`

Frase de liderazgo: **el contenido se migra a mano; yo automatizo que el SEO no se rompa.**

---

## OBJETIVO DEL OTRO CHAT

Dejar Drupal **demostrablemente mejor que WP** en el lote de Jairo, con evidencia (curl, title/meta, related, schema, noindex staging, 301). No reescribir 115 posts a mano en una sesión. Prioridad:

### P0 — no negociable (cutover / demo)

1. **Staging noindex:** meta `noindex, nofollow` en todo el host IP **y** `Disallow: /` en robots.txt de staging (o basic auth). Hoy Google puede indexar la IP y canibalizar www.
2. **Canonical absoluto de producción** en theme/Metatag: `https://www.perugrandtravel.com{path}/` — nunca la IP, nunca relativo.
3. **JSON-LD:**
   - Tours: `TouristTrip` + `Product`/`Offer` (precio de tarifario, no inventar) + `FAQPage` si hay FAQ en la ficha
   - Blogs: `BlogPosting` + `BreadcrumbList` + `FAQPage` en P0
   - Home: `TravelAgency` (RUC 20603059302, Av. El Sol 948 int. 320, geo -13.5167, -71.9785)
4. **Related correcto en blogs:** Things MP / Museums / Circuit 3 deben enlazar **tours del lote** (`classic-machu-picchu-5d`, `incredible-machu-picchu-2d`, `machu-picchu-express-3d`, `the-classic-salkantay-trek-5d`), **nunca** Lima parks.
5. **Snippets P0 blogs** (copiar spec WP de Jairo / next. — no la plantilla Rank Math `| Travel guide`):
   - Things MP: title `12 Things to Do in Machu Picchu (2026 Guide)` (ya está) — completar **enlaces a 4 tours**, quitar related Lima, FAQ schema
   - Circuit 3: title `Machu Picchu Circuit 3 2026: 3A–3D Tickets Explained` · H1 que nombre el ticket · meta que diga letter + TuBoleto + operador
   - Museums: title `Museums in Machu Picchu 2026: Site Museum & Casa Concha` — cortar `| Travel guide`
6. **WhatsApp como CTA de negocio** en tour (no carrito como único path). Confirmar que Salkantay no vuelve a “Add to cart” sin WA visible.
7. **Cache anónimo:** salir de `no-cache, private` en HTML de tour/blog (Page Cache + Dynamic Page Cache). El PSI 13 / LCP 18s del 28 ago es en gran parte esto.
8. **Trailing slash:** decidir 301 único (`/blog/slug/` ↔ `/blog/slug`) igual que WP (WP usa slash). Cadenas 301 = pérdida de crawl.

### P1 — ganar al resto del cuarteto

9. **Mapa 301 blogs:** importar `redirects-blog-301.csv` al módulo Redirect: `/blog/{categoria}/{slug}/` → `/blog/{slug}/`. 115/115 del bloque Jairo canibalizan. Quien no haga esto en Drupal **mata** las 99k impr.
10. **GEO en tours** (ya en HTML v7): `geo.placename`, ICBM, Name/Alt/Title de las 6 fotos. Extender a blogs P0 (Machu Picchu, Cusco).
11. **hreflang de verdad:** o se implementan ES/PT con slug paridad, o se quitan los alternate basura que apuntan a la IP. Hoy hay `hreflang=pt-br/es` sin URL canónica de producción.
12. **CSS maestro** de Einel en theme global (`tour-maestro-styles.css`) — el HTML v7 sin CSS se ve peor que Tourmaster.
13. **Borrar / noindex producto #68** y cualquier `/product/N` residual; 301 `/product/{id}` → `/tour/{slug}` del mapa.
14. **Flood control:** documentar batch de media (WebP a menudo bloqueado — JPEG ≤1600 q82 es el estándar Jairo). No subir 18 galerías a mano en una sesión.
15. **QA automatizable:** extender `check-urls.sh` a los 18 tours + 3 blogs P0 (status, title, canonical host, presencia JSON-LD, presencia `/tour/` en related). Scorecard del experimento: `mi-carrera/EXPERIMENTO-4-ESTRATEGIA-JAIRO.md`.

### P2 — no distrae la demo

16. i18n completo ES/PT en Drupal (next. ya lo tiene; Drupal no es el lugar de pelear 3 WP).
17. Reescribir los 115 bodies. Einel export/importó; Jairo mejora copy **en next. (pgt-web)** para P0. En Drupal: snippets + related + schema + 301. Copy fino solo P0.
18. CWV de agencia (theme pesado ~350 KB tour). Mitigar cache + hero preload + menos JS; no prometas Lighthouse 100 en Drupal.

---

## CÓMO MEDIR “MEJOR QUE WP” (misma URL)

No uses clics de next. (noindex). Compara **www WP vs staging Drupal** en:

| Check | WP hoy | Drupal debe |
|---|---|---|
| Title ≤60, keyword + 2026 / ticket | Things MP sí (Jairo 28 ago). Circuit 3 **no** | Circuit 3 y Museums al estándar Things MP |
| Meta 120–160, intención BOFU | Mixed | Las 3 P0 |
| Body sin “Facebook icon / View Tour” | Circuit 3 WP sucio | Drupal Circuit 3 ya tiene H2 reales — **no re-importar scrape** |
| Related = tours que se venden | WP a veces sí | Drupal Things MP **falla** (Lima) |
| Schema Article/FAQ/Product | Rank Math parcial | JSON-LD real, Rich Results Test |
| Canonical https www | Sí | No IP |
| CTA WA | Plugin | Visible + mismo número de negocio |
| 301 categoría blog | Algunos 301 | Los 115 del CSV |
| CWV | PSI 55 Salkantay | Mejorar vs 13; no hace falta ganar a Next |

**WP live de Jairo (Things MP, 28 ago):** SÍ mostrarlo como **oficio** (Rank Math snippet + GSC request indexing + plantilla). **NO** decir que subió el CTR. Export GSC 4–31 ago: esa URL aparece con **1 impresión / 0 clics** (indexación rara / ventana corta). Baseline del sheet (6.115/1) es otro periodo. Próxima prueba: GSC lunes+ vs sheet.

---

## MÉTODO DE TRABAJO EN ESE CHAT

1. Re-auditar con curl las 18 URLs `/tour/{slug}` + 3 blogs P0. Actualizar `08-investigacion/DRUPAL-STAGING-REVISION-*.md` (el del 29 ago está **obsoleto** en blogs 404 y cart).
2. Parchear theme/Metatag/schema/robots **con Einel** si no hay acceso admin; si hay acceso, implementar y dejar capturas.
3. No inventar precios. Tarifario / maestro CSV.
4. No cutover DNS.
5. Entregar: diff de checklist `CHECKLIST-PRE-LAUNCH-DRUPAL.md`, script QA, y 1 página “qué es mejor que WP en el lote Jairo” para que Jairo la lea en sala.

Nombre de pila: **Areli** (no Arely). Ricardo **no** es gate de precios.

---

## FIN DEL PROMPT

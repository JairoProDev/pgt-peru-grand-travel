# Informe — Lote 18 tours (WordPress → Drupal staging → Next/CMS)

**Autor:** Jairo Saul Salas Quiñones — Analista SEO/GEO  
**Fecha:** 4–5 sep 2026  
**Audiencia:** Clever · Elizabeth · Marketing  
**Ámbito:** Bloque tours asignado a Jairo (18 paquetes)  
**Entornos:**


| Entorno             | URL base                                                             | Rol en la historia                          |
| ------------------- | -------------------------------------------------------------------- | ------------------------------------------- |
| WordPress (prod EN) | [https://www.perugrandtravel.com](https://www.perugrandtravel.com)   | Origen / “cómo estaba”                      |
| Drupal staging      | [http://147.135.114.64](http://147.135.114.64)                       | Migración institucional + estándar del lote |
| Next beta + CMS     | [https://next.perugrandtravel.com](https://next.perugrandtravel.com) | Salto con código / CMS propio               |


---



## 0. Mensaje ejecutivo (30 segundos)

> Migré y estandaricé **mis 18 tours**: de un WordPress funcional pero ruidoso, a un **Drupal staging completo (18/18 sin Page not found)** con contenido limpio, GEO, media y tabs consistentes.  
> Eso demuestra **dominio del proceso y del SEO operativo**.  
> El siguiente salto —ya visible en **next.perugrandtravel.com**— es lo que WordPress y Drupal **no pueden dar aquí**: control fino de performance, schema, i18n y edición con preview SEO.  
> No critico las herramientas por desconocerlas: las conozco… y por eso veo el techo.

---



## 1. Inventario del lote (18 tours asignados)

Bloque equipo: **Tours 3** (Arely 1 · Lizet 2 · **Jairo 3** · Ricardo 4).  
Fuente: hoja `tours jairo` · Sheet keywords PGT.


| #   | Product ID | Tour                                               | Slug                                                           | Precio (pack) | Staging                                                                                          |
| --- | ---------- | -------------------------------------------------- | -------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------ |
| 1   | 57         | Humantay Lake Hike (Full Day)                      | `humantay-lake-full-day`                                       | US$ 90        | [abrir](http://147.135.114.64/tour/humantay-lake-full-day)                                       |
| 2   | 58         | Tour South Valley                                  | `tour-south-valley-cusco`                                      | US$ 60        | [abrir](http://147.135.114.64/tour/tour-south-valley-cusco)                                      |
| 3   | 59         | Inca Bridge of Q’eswachaka Full Day                | `qeswachaka-bridge-full-day`                                   | US$ 90        | [abrir](http://147.135.114.64/tour/qeswachaka-bridge-full-day)                                   |
| 4   | 60         | Cusco Planetarium Experience                       | `cusco-planetarium`                                            | US$ 50        | [abrir](http://147.135.114.64/tour/cusco-planetarium)                                            |
| 5   | 61         | Wonder of Peru Coast, Andes and Rainforest 13D/12N | `wonder-of-peru-coast-andes-and-rainforest-13d`                | US$ 2 159     | [abrir](http://147.135.114.64/tour/wonder-of-peru-coast-andes-and-rainforest-13d)                |
| 6   | 62         | Salkantay SKY Trek 4 days                          | `salkantay-trek-4-days`                                        | US$ 699       | [abrir](http://147.135.114.64/tour/salkantay-trek-4-days)                                        |
| 7   | 9          | Salkantay SKY Trek 5 days                          | `the-classic-salkantay-trek-5d`                                | US$ 731       | [abrir](http://147.135.114.64/tour/the-classic-salkantay-trek-5d)                                |
| 8   | 63         | Choquequirao Trek 5 days                           | `choquequirao-trek-5d`                                         | US$ 620       | [abrir](http://147.135.114.64/tour/choquequirao-trek-5d)                                         |
| 9   | 64         | Tour of Maras, Moray & Salineras                   | `maras-moray-and-the-salineras-full-day`                       | US$ 60        | [abrir](http://147.135.114.64/tour/maras-moray-and-the-salineras-full-day)                       |
| 10  | 65         | Sacred Valley + Short Inca Trail 3 days            | `sacred-valley-short-inca-trail-3d`                            | US$ 620       | [abrir](http://147.135.114.64/tour/sacred-valley-short-inca-trail-3d)                            |
| 11  | 66         | Incredible Machu Picchu 2D/1N                      | `incredible-machu-picchu-2d`                                   | US$ 439       | [abrir](http://147.135.114.64/tour/incredible-machu-picchu-2d)                                   |
| 12  | 67         | Machu Picchu Express 3D/2N                         | `machu-picchu-express-3d`                                      | US$ 598       | [abrir](http://147.135.114.64/tour/machu-picchu-express-3d)                                      |
| 13  | 69         | Machu Picchu Moderate 4D/3N                        | `machu-picchu-moderate-4d`                                     | US$ 612       | [abrir](http://147.135.114.64/tour/machu-picchu-moderate-4d)                                     |
| 14  | 76         | Machu Picchu Challenge 8D/7N                       | `machu-picchu-challenge-8d`                                    | US$ 1 009     | [abrir](http://147.135.114.64/tour/machu-picchu-challenge-8d)                                    |
| 15  | 71         | Spectacular Cusco 7 days                           | `spectacular-cusco-7-days`                                     | US$ 886       | [abrir](http://147.135.114.64/tour/spectacular-cusco-7-days)                                     |
| 16  | 72         | Grand Deluxe Casa Andina 5 days                    | `grand-deluxe-cusco-machu-picchu-by-casa-andina-hotels-5-days` | US$ 1 264     | [abrir](http://147.135.114.64/tour/grand-deluxe-cusco-machu-picchu-by-casa-andina-hotels-5-days) |
| 17  | 73         | Grand Deluxe Inkaterra 5 days                      | `grand-deluxe-cusco-machu-picchu-by-inkaterra-hotels-5-days`   | US$ 1 836     | [abrir](http://147.135.114.64/tour/grand-deluxe-cusco-machu-picchu-by-inkaterra-hotels-5-days)   |
| 18  | 74         | Corpus Christi in Cusco 4 days                     | `cusco-corpus-christi`                                         | US$ 350*      | [abrir](http://147.135.114.64/tour/cusco-corpus-christi)                                         |


Precio Corpus Christi **sin verificar** con deck Drive / cotizador (único `price_unverified` del inventario).

**Demo recomendada en vivo:** Q’eswachaka · backup Challenge 8D · alternativa Humantay.

**Estado staging (verificado 4 sep 2026):**

- **18/18** HTTP 200 en `/tour/{slug}` — **0 Page not found**
- **18/18** badges Overview en estructura correcta (`<ul>/<li>`)
- **17/18** con galería decente (≥4 imágenes en página); Salkantay 5D aún flojo (~3)

---



## 2. Lo que WordPress sí hacía bien (reconocer)

No todo estaba mal. Conviene decirlo para no sonar solo crítico:


| Bien en WP                     | Evidencia / valor                                                                |
| ------------------------------ | -------------------------------------------------------------------------------- |
| **Titles SEO** en varios tours | Humantay / Q’eswachaka / Challenge ya tenían title útil (no solo el H1 genérico) |
| **Meta description** presente  | ~116–127 caracteres en muestras auditadas                                        |
| **Canonical absoluto HTTPS**   | URL canónica clara en prod                                                       |
| **og:image**                   | Open Graph con imagen (compartir en redes)                                       |
| **JSON-LD**                    | Había structured data (aunque a veces frágil / incompleto)                       |
| **Catálogo vivo**              | El negocio opera; no era un sitio vacío                                          |
| **Contenido rico**             | Itinerarios largos, includes, pricing — materia prima real                       |


**Frase útil:**  
*“WP ya tenía señales SEO básicas. El problema no era ‘cero SEO’: era ruido, deuda técnica y falta de gobernanza a escala.”*

---



## 3. Errores, malas prácticas y métricas débiles encontradas (WP + proceso previo)



### 3.1 Contenido / HTML / UX


| Hallazgo                                                                  | Impacto                                                                   |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| HTML de page builder ruidoso (shortcodes, spans, estilos inline)          | Difícil de migrar limpio; UX inconsistente                                |
| Listas con emojis decorativos densos                                      | Patrón “contenido IA”; menos confianza editorial                          |
| Tabs / bloques vacíos o incompletos en origen                             | Planetarium, Q’eswachaka, Corpus, Wonder (p. ej. what_to_bring / pricing) |
| Entities dobles / tipografía rota (`’` visible, HTML entities en títulos) | Aspecto poco profesional                                                  |
| **Leak CSS en datos de producto** (Humantay Duration = `19px ;" >`)       | Badges Overview corruptos; error de datos, no solo visual                 |
| Promos laterales mezcladas como “galería” del tour                        | Imágenes irrelevantes (bodas, thumbs 700×500 de otros tours)              |




### 3.2 SEO / GEO / Media


| Hallazgo                                                        | Impacto                                 |
| --------------------------------------------------------------- | --------------------------------------- |
| **Sin geo.placename / geo.region / ICBM** en HTML WP (muestras) | Señal débil para GEO / entidades lugar  |
| Muchas imágenes por página (51–94 en muestras)                  | Peso, ruido, LCP potencial              |
| Alt vacíos o genéricos en parte del lote                        | Image SEO y accesibilidad flojos        |
| HTML muy pesado en WP (≈196–327 KB solo HTML en muestras)       | Performance y crawl cost                |
| Canibalización / keywords en sheet (contexto bloque)            | Riesgo de pelear URLs del mismo dominio |




### 3.3 Performance / métricas (señales técnicas auditadas)

Comparativa rápida **misma URL de tour** (HTML renderizado, 4 sep 2026):


| Tour         | Entorno | HTML ≈     | `<img>` | Alt vacíos* | GEO meta | JSON-LD | og:image |
| ------------ | ------- | ---------- | ------- | ----------- | -------- | ------- | -------- |
| Humantay     | WP      | **200 KB** | 53      | 4           | No       | Sí      | Sí       |
| Humantay     | Drupal  | **336 KB** | 50      | 3           | **Sí**   | No      | No       |
| Humantay     | Next    | **98 KB**  | 11      | **0**       | **Sí**   | **Sí**  | **Sí**   |
| Q’eswachaka  | WP      | 196 KB     | 51      | 4           | No       | Sí      | Sí       |
| Q’eswachaka  | Drupal  | 331 KB     | 49      | 2           | Sí       | No      | No       |
| Q’eswachaka  | Next    | **101 KB** | 13      | **0**       | Sí       | Sí      | Sí       |
| Challenge 8D | WP      | **327 KB** | **94**  | 4           | No       | Sí      | Sí       |
| Challenge 8D | Drupal  | 350 KB     | 49      | 2           | Sí       | No      | No       |
| Challenge 8D | Next    | **143 KB** | 13      | **0**       | Sí       | Sí      | Sí       |


Conteo heurístico sobre atributos `alt` vacíos o ausentes en `<img>` del HTML.

**Lectura para Clever:**  
WP y Drupal cargan mucho HTML/chrome de theme. Next entrega **menos peso HTML y cero alt vacío** en estas muestras — ahí está el salto de performance cuando hay control de código.

### 3.4 Operación / Drupal (límites del proceso)


| Hallazgo                                                       | Impacto                                                |
| -------------------------------------------------------------- | ------------------------------------------------------ |
| **Flood control 300 s** entre saves                            | Imposible pulir 18 tours a ritmo humano normal         |
| Media Library modal (no file input en form)                    | Subida de galerías frágil / lenta                      |
| Pathauto pelea aliases                                         | Riesgo de URLs no `/tour/{slug}` si no se fuerza       |
| CKEditor 5 fusionaba badges `<span>`                           | Overview “roto” (Challenge) hasta rediseño `<ul>/<li>` |
| CSS maestro no cargado en theme (Einel)                        | Estilos dependen de `<style>` inline por tab           |
| Producto basura parcial **#68** `Amazon rainforest express-3d` | Ruido en catálogo staging                              |


---



## 4. Qué se hizo en la migración a Drupal (mejoras reales)



### 4.1 Migración “completa” (no solo copiar-pegar)

1. **Pack maestro por tour** (`drupal-pack.json`): título, precio, tabs, media, meta, taxonomías, GEO.
2. **HTML limpio v7** (sin emojis decorativos; listas • ✓ ✕; badges en lista; callout GEO).
3. **Import a Products** anymerce: 5 tabs fijos (Overview · Itinerary · Included · Pricing · What to Bring).
4. **Alias canónico** `/tour/{slug}` — 18/18 responden 200.
5. **Metatags** title / description / keywords + advanced GEO (region, placename, ICBM) + robots / max-image-preview.
6. **Media:** hero (`field_anymerce_media`) + slider (`field_prod_slid_med`) + Name / Alt / Title; JPEG optimizados ≤1600px.
7. **Sanitización de datos** (Duration corrupta, entities, filtros de galería).
8. **Estándar editorial** alineado al lote de compañeros (menos “look IA”).
9. **Inventario de readiness** (score promedio ≈ **98/100** en CSV maestro).
10. **Trazabilidad:** BITACORA, QUE-HACER-AHORA, scripts reproducibles, comando de estado.



### 4.2 Capas tocadas (SEO · GEO · UX/UI)


| Capa             | Qué cambió en Drupal staging                                                          |
| ---------------- | ------------------------------------------------------------------------------------- |
| **SEO on-page**  | Titles/meta preservados o mejorados; H1 producto; tabs legibles; internal consistency |
| **GEO**          | geo placename/region/ICBM; callout “Cusco, Peru + keyword”                            |
| **Image SEO**    | Filenames semánticos; Alt/Title; compresión; menos thumbs basura                      |
| **UX contenido** | Badges claros; acordeones de días; includes ✓ / ✕; pricing hero                       |
| **UI visual**    | CSS crítico embebido; estilo sobrio (sin emoji spam)                                  |
| **Operación**    | Un estándar repetible para el resto del equipo                                        |




### 4.3 Limitantes honestas (Drupal / sin tocar código del theme)

En staging **no** controlamos a fondo:

- Core Web Vitals del theme (LCP/CLS real de plantilla)
- JSON-LD / Offer / TouristTrip limpio como código
- `og:image` automático por producto (hoy ausente en muestras Drupal)
- hreflang EN/ES/PT sin huecos
- CSS global del theme (pendiente Einel)
- Flood control / DX de Media Library
- Eliminar chrome pesado del HTML (Drupal HTML > WP en KB en muestras)

**Frase clave:**  
*“En Drupal llevamos el lote al máximo que el CMS + permisos permiten. El techo ya no es el analista: es la herramienta.”*

---



## 5. El salto en Next / CMS propio (exponencial)

Beta: [https://next.perugrandtravel.com](https://next.perugrandtravel.com) · Admin CMS: `/admin/`

### 5.1 Qué ya se ve mejor vs WP y Drupal (muestras)


| Señal                   | WP          | Drupal staging     | Next beta               |
| ----------------------- | ----------- | ------------------ | ----------------------- |
| HTML más liviano        | ~200–327 KB | ~330–350 KB        | **~98–143 KB**          |
| Imágenes en página      | 50–94       | ~49–50             | **11–13** (más control) |
| Alt vacíos              | varios      | algunos            | **0**                   |
| GEO                     | débil       | fuerte (meta)      | fuerte                  |
| JSON-LD                 | sí (legado) | no en muestra      | **sí**                  |
| og:image                | sí          | no                 | **sí**                  |
| Canonical absoluto      | sí          | relativo `/tour/…` | sí HTTPS                |
| Edición con preview SEO | no          | limitada           | **sí (pitch interno)**  |




### 5.2 Narrativa de 3 actos (slide)

1. **WordPress** — Operaba, pero con deuda y ruido.
2. **Drupal staging** — Gobernanza + estándar SEO/GEO del lote (entrega institucional).
3. **Next + CMS** — Mismo contenido, **producto digital**: performance, schema, i18n, preview, equipo más rápido.

---



## 6. Auditoría: qué falta mejorar ANTES / DURANTE la presentación



### 6.1 Drupal staging — pendientes prioritarios


| Prioridad | Ítem                                                     | Por qué importa en demo       |
| --------- | -------------------------------------------------------- | ----------------------------- |
| P0        | **Salkantay 5D (#9)** — solo ~3 imgs live                | Único flojo de galería        |
| P0        | **Alt vacíos** restantes (1–2 por tour; Humantay 2)      | Si abren DevTools / Image SEO |
| P0        | Pedir borrar **#68** basura                              | Catálogo limpio               |
| P1        | **og:image** / Advanced Image en metatags                | Compartir / preview           |
| P1        | CSS global `tour-maestro-styles.css` (Einel)             | Menos dependencia inline      |
| P1        | Corpus Christi: **validar precio** con Ops/Drive         | Único unverified              |
| P1        | Deluxe Casa Andina / Inkaterra: **modelo Drive** ausente | Gaps documentados             |
| P2        | Flood control temporal en staging                        | Velocidad de pulido           |
| P2        | JSON-LD Product/Trip (módulo/theme)                      | Paridad rich results          |




### 6.2 Next beta — pendientes prioritarios


| Prioridad | Ítem                                             | Nota                           |
| --------- | ------------------------------------------------ | ------------------------------ |
| P0        | **QA visual de los 18** en `next.…/tour/{slug}/` | Misma lista que Drupal         |
| P0        | PageSpeed / CWV en 2–3 URLs demo (móvil)         | Evidencia cuantitativa         |
| P0        | Confirmar precios = pack / sheet OTAS            | Evitar discrepancia en vivo    |
| P1        | ES/PT: no clonar EN; contenido real por locale   | Ya hay trabajo de locale 5 sep |
| P1        | Evento `whatsapp_click` → GA4                    | Funnel medible                 |
| P1        | Hero/gallery finales (calidad NAS/Drive)         | “Wow” visual                   |
| P2        | Schema TouristTrip / FAQ donde aplique           | Diferenciador técnico          |
| P2        | Redirect map WP→Next versionado                  | Cutover seguro                 |




### 6.3 Checklist rápido pre-demo (15 min)

- [ ] Abrir Q’eswachaka en Drupal + Next (tabs, fotos, precio)  
- [ ] Abrir Challenge 8D (badges duración/dificultad)  
- [ ] Confirmar que nadie ve #68 basura  
- [ ] 1 captura PageSpeed Next vs WP (aunque sea orientativa)  
- [ ] Precio Humantay US$ 90 (no el scrape viejo erróneo)  

---



## 7. Tabla resumen “antes → después → siguiente nivel”


| Dimensión           | WordPress (antes) | Drupal staging (ahora)  | Next + CMS (siguiente)     |
| ------------------- | ----------------- | ----------------------- | -------------------------- |
| Disponibilidad lote | URLs prod OK      | **18/18 staging OK**    | Catálogo beta editable     |
| Limpieza contenido  | Ruidoso           | **v7 estándar**         | Modelo tipado + preview    |
| GEO                 | Débil             | **Meta GEO**            | GEO + API / citabilidad    |
| Imágenes            | Muchas + ruido    | Galería filtrada + Alt  | Menos peso + 0 alt vacío*  |
| Performance HTML    | Pesado            | Aún pesado (theme)      | **~2–3× más liviano***     |
| Schema              | Legado            | Ausente en muestra      | Presente*                  |
| Velocidad de equipo | Manual tribal     | Packs + proceso         | CMS + Live Preview SEO     |
| Techo               | Plugins / builder | Módulos / flood / theme | **Código = control total** |


En muestras auditadas 4 sep 2026 (Humantay, Q’eswachaka, Challenge).

---



## 8. Conclusión para Clever / jefatura

1. **Entrega:** 18 tours del bloque Jairo migrados y vivos en Drupal staging, sin 404, con estándar SEO/GEO/UX.
2. **Método:** diagnóstico honesto de WP (lo bueno y lo malo) + implementación medible, no solo “opinión”.
3. **Límite:** Drupal/WP alcanzan un techo operativo y técnico que ya estamos tocando.
4. **Propuesta de valor:** el mismo talento, con **CMS propio + front en código**, multiplica calidad, velocidad y ventaja vs agencias que solo optimizan plugins.
5. **Próximo paso visible:** perfeccionar el lote en **next.perugrandtravel.com** y medir CWV / conversión.

---



## Anexo A — Comandos de verificación

```bash
# Estado lote Drupal
python3 03-seo/scripts/status-tours-jairo.py --live

# Demo
# http://147.135.114.64/tour/qeswachaka-bridge-full-day
# https://next.perugrandtravel.com/tour/qeswachaka-bridge-full-day/
```



## Anexo B — Archivos de soporte

- `03-seo/BLOQUE-JAIRO.md` — asignación  
- `03-seo/datos/wp-export-tours-jairo/*/drupal-pack.json` — fuente maestra  
- `03-seo/datos/wp-export-tours-jairo/MIGRATION-MASTER-INVENTORY.csv` — readiness  
- `mi-carrera/PRESENTACION-4SEP-TOURS-SEO-GEO.md` — guion capas SEO  
- `mi-carrera/CHECKLIST-SEO-CAPAS.md` — mapa completo  
- `mi-carrera/PRESENTACION-4SEP-ONEPAGER-CLEVER.md` — one-pager  
- `mi-carrera/presentacion-4sep.html` — slides

---

*Informe basado en packs locales + verificación HTTP live staging/Next/WP (4 sep 2026). Afirmar solo lo medido; precios con* `*` *pendientes de Ops.*
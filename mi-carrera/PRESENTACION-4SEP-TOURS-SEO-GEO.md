# Informe presentación — Migración tours + SEO/GEO (Jairo)

**Fecha:** 4 sep 2026 (exponer)  
**Autor:** Jairo Saul Salas Quiñones — Analista SEO/GEO  
**Audiencia:** Clever + Marketing (mixtos: negocio + técnico)  
**Ámbito:** 18 tours bloque Jairo → Drupal staging

---

## 0. Apertura (2 min — para Clever / no técnicos)

> “En una semana pasamos de un bloque de WordPress a **18 tours publicados en staging Drupal**, con contenido limpio, metadatos GEO, URLs canónicas y galerías listas.  
> El objetivo de negocio no es ‘llenar Drupal’: es **que un viajero encuentre, confíe y consulte** — en Google y en IA (ChatGPT, Perplexity, Gemini).  
> Hoy muestro **qué mejoró**, **por qué importa al negocio**, y **hasta dónde llega Drupal/WordPress** frente a un sitio con control total de código.”

**Una frase de cierre de apertura:**  
*“No cambiamos de herramienta porque no las entendamos: las conocemos bien… y por eso vemos el techo.”*

---

## 1. Resumen ejecutivo (directo al grano)

| Antes (WP / lote sin padronizar) | Ahora (staging Drupal — bloque Jairo) |
|---|---|
| HTML ruidoso, estilos rotos, emojis “look IA” | HTML v7 limpio: badges, listas •✓✕, callout GEO |
| Alias inconsistentes / riesgo 404 | **18/18** responden HTTP 200 en `/tour/{slug}` |
| Meta débil / sin GEO estructurado | Title, description, keywords + GEO region/placename/ICBM |
| Galerías incompletas / alt vacíos | Pipeline: 6 imgs/tour optimizadas + Name/Alt/Title |
| Trabajo manual lento | Scripts de import + flood control + packs versionados |

**Resultado para el negocio:** base lista para revisión visual mañana; menos riesgo de “Page not found”; contenido alineado a búsqueda + IA; proceso reproducible para el resto del equipo.

---

## 2. Qué se entregó (evidencia)

### 2.1 Inventario staging (URLs canónicas)

Todas verificadas **HTTP 200** (sin Page not found):

| Product ID | Tour | URL staging |
|---|---|---|
| 57 | Humantay Lake | `/tour/humantay-lake-full-day` |
| 58 | South Valley | `/tour/tour-south-valley-cusco` |
| 59 | Q’eswachaka | `/tour/qeswachaka-bridge-full-day` |
| 60 | Planetarium | `/tour/cusco-planetarium` |
| 61 | Wonder of Peru 13D | `/tour/wonder-of-peru-coast-andes-and-rainforest-13d` |
| 62 | Salkantay 4D | `/tour/salkantay-trek-4-days` |
| 9 | Salkantay SKY 5D | `/tour/the-classic-salkantay-trek-5d` |
| 63 | Choquequirao 5D | `/tour/choquequirao-trek-5d` |
| 64 | Maras & Moray | `/tour/maras-moray-and-the-salineras-full-day` |
| 65 | Sacred Valley + Short Inca Trail | `/tour/sacred-valley-short-inca-trail-3d` |
| 66 | Incredible Machu Picchu 2D | `/tour/incredible-machu-picchu-2d` |
| 67 | Machu Picchu Express 3D | `/tour/machu-picchu-express-3d` |
| 69 | Machu Picchu Moderate 4D | `/tour/machu-picchu-moderate-4d` |
| 76 | Machu Picchu Challenge 8D | `/tour/machu-picchu-challenge-8d` |
| 71 | Spectacular Cusco 7D | `/tour/spectacular-cusco-7-days` |
| 72 | Grand Deluxe Casa Andina | `/tour/grand-deluxe-…-casa-andina-…` |
| 73 | Grand Deluxe Inkaterra | `/tour/grand-deluxe-…-inkaterra-…` |
| 74 | Corpus Christi | `/tour/cusco-corpus-christi` |

Base: `http://147.135.114.64`

### 2.2 Mejoras de contenido (capa on-page)

1. **Estructura de tabs** fija: Overview · Itinerary · Included · Pricing · What to Bring  
2. **Badges** (duración, dificultad, tipo, temporada, idioma) resistentes a CKEditor  
3. **GEO callout** con lugar + keyword de intención  
4. **Listas tipográficas** (no emojis decorativos) → menos “patrón IA”, más confianza  
5. **Precio + SKU + taxonomías** destino/categoría  
6. **Metatags** básicos + avanzados (robots, max image preview, GEO)

### 2.3 Imágenes (capa media / Image SEO)

Drupal Product → pestaña **Media and links** usa **3 campos de media**:

| Campo Drupal | Uso | Cantidad objetivo |
|---|---|---|
| `field_anymerce_media` | Imagen principal (hero / card) | **1** |
| `field_prod_slid_med` | Slider / galería | **5–6** |
| `field_prod_broch_med` | Brochure PDF/imagen | opcional |

Por cada archivo de media, Drupal pide **3 metadatos**:

1. **Name** — nombre interno del media entity  
2. **Alt text** — accesibilidad + Image SEO (lo que indexa Google Images)  
3. **Title** — tooltip / refuerzo semántico  

**Estándar Jairo aplicado:**

- Fuente: fotos reales del tour en WP (filtradas: sin promos laterales / bodas / unrelated)  
- Formato listo para upload: **JPEG ≤1600px, q82, progressive** (Drupal acepta jpeg/png/gif; webp a menudo bloqueado en Media Library)  
- Naming SEO: `{slug}-hero-….jpg` / `{slug}-gallery-N-….jpg`  
- Alt con **destino + tour + marca** (no “IMG_5032”)  
- Sweet spot: **6 imágenes** (1 hero + 5 gallery) — equilibrio conversión / peso / LCP  

Scripts:

```bash
node 03-seo/scripts/optimize-tour-images.mjs
node 03-seo/scripts/upload-tour-media-to-drupal.mjs --slug=TOUR
```

---

## 3. Comparativa “antes vs después” (para slide)

| Dimensión | Antes | Después | Impacto negocio |
|---|---|---|---|
| Disponibilidad URL | Riesgo 404 / alias random | 18/18 HTTP 200 `/tour/…` | Confianza en demo + QA |
| Claridad contenido | HTML WP sucio | Tabs + badges + GEO | Menos fricción → más consulta |
| Señal a Google/IA | Débil / inconsistente | Meta + GEO + alt | Mejor elegibilidad SERP/GEO |
| Velocidad de equipo | Copy-paste manual | Packs + scripts | Horas → minutos por tour |
| Riesgo reputacional | Look “hecho con IA” | Estilo editorial limpio | Marca más seria |
| Imágenes | 0–1 / alt vacío | 6 lista + Name/Alt/Title | CTR visual + Image Pack |

---

## 4. Checklist SEO por capas (mapa completo)

> Mensaje clave: **conozco el mapa completo**. En Drupal/WP solo podemos jugar **algunas capas**. El resto queda bloqueado o a medias.

### Capa A — Fundamentos (on-page)

- [x] Title / meta description únicos  
- [x] H1 = producto; jerarquía H2/H3 en tabs  
- [x] URL legible `/tour/{slug}`  
- [x] Contenido útil (itinerario, includes, pricing)  
- [x] Internal linking (parcial — depende del theme)  
- [ ] FAQ schema por tour *(limitado en Drupal sin módulos/dev)*  
- [ ] Versionado de copy con preview por PR  

### Capa B — Técnico (crawl / index / CWV)

- [x] Canonical  
- [x] Robots / max-image-preview  
- [ ] Core Web Vitals como código (LCP/CLS control fino)  
- [ ] HTML edge caching / ISR  
- [ ] Redirect map versionado + tests CI  
- [ ] Sitemap por idioma automático al deploy  
- [ ] hreflang EN/ES/PT sin huecos  

### Capa C — Media / Image SEO

- [x] Alt descriptivo + destino  
- [x] Nombre de archivo semántico  
- [x] Compresión / tamaño controlado  
- [ ] Responsive `srcset` fino por breakpoint *(theme)*  
- [ ] OG image automática por tour  
- [ ] CDN + transform on-the-fly  

### Capa D — Structured data / rich results

- [~] Offer/Product (depende del módulo anymerce)  
- [ ] `TouristTrip` / `Trip` schema completo  
- [ ] `AggregateRating` limpio (sin Offer roto)  
- [ ] BreadcrumbList consistente  
- [ ] FAQPage + HowTo donde aplique  

### Capa E — GEO / AI Overviews / LLMs

- [x] geo.placename / region / ICBM  
- [x] Lenguaje factual + entidad lugar  
- [x] Evitar patrón “contenido genérico IA”  
- [ ] Fuente canónica machine-readable (JSON API propia)  
- [ ] Citability: datos precio/incluye como campos tipados  
- [ ] Feed para partners / OTAs  

### Capa F — Medición / growth

- [~] GA4 / GSC conectados (infra Jairo)  
- [ ] Eventos funnel tour → WhatsApp → lead  
- [ ] Experimentos A/B de hero/CTA  
- [ ] Alertas de caída de URL post-deploy  

### Capa G — Operación de equipo

- [x] Pack maestro por tour (`drupal-pack.json`)  
- [x] Scripts de import reproducibles  
- [ ] Roles: editor ve solo lo que debe  
- [ ] Checks pre-publish (precio, alt, canonical)  
- [ ] Onboarding de un nuevo SEO en &lt;1 día  

---

## 5. Límites de Drupal y WordPress (dominio de herramientas)

### WordPress (lo que ya vivimos)

| Fortaleza | Techo / costo |
|---|---|
| Ecosistema plugins | Conflictos, deuda, CWV frágil (page builders) |
| Familiar para editores | HTML sucio, shortcodes, CSS leak en contenido |
| Rápido de “publicar” | Difícil de **gobernar** SEO a escala (73 tours × idiomas) |

### Drupal 11 (staging actual)

| Fortaleza | Techo / costo |
|---|---|
| Modelo de contenido robusto (Product, paragraphs, media) | Media Library + flood control = fricción operativa |
| Campos tipados (mejor que WP free-form) | Schema/CWV/i18n dependen de módulos + theme (no del SEO) |
| Roles/permisos enterprise | Personalizar UX de edición = proyecto PHP/theme, no “configuración rápida” |
| Bueno para migración institucional | **No** es el techo de productividad del equipo de marketing |

**Frase para slide:**  
*“Drupal nos da orden. No nos da velocidad de innovación ni control fino de SEO técnico.”*

### Lo que un CMS propio (código + admin a medida) desbloquea

Sin nombrar un vendor concreto — es **arquitectura**:

1. **Tour = modelo de datos** (precio, días, includes, GEO, media) → no HTML pegado  
2. **SEO como código**: schema, hreflang, redirects, sitemaps en CI  
3. **Admin a medida** para Lizet/Ricardo/CM: ven lo necesario, no rompen lo demás  
4. **Automatización + IA asistida** con guardrails (bulk meta, QA pre-publish)  
5. **CWV de producto**, no de “esperar que el theme lo arregle”  
6. **Onboarding**: un empleado nuevo opera el sistema, no pelea con 3 CMSs  

**Mensaje estratégico (sin confrontar):**  
*“Hoy el equipo compite con una mano atada. Con control de producto digital, el mismo talento SEO rinde 3–5× y podemos superar a agencias que solo optimizan plugins.”*

---

## 6. Guion sugerido (12–15 min)

| Min | Bloque | Qué decir |
|---|---|---|
| 0–2 | Apertura | Negocio: encontrar → confiar → consultar |
| 2–5 | Demo live | Abrir 2–3 tours al azar; tabs; badges; URL; imágenes |
| 5–8 | Antes/después | Tabla sección 3 |
| 8–11 | Mapa SEO capas | Mostrar checklist; marcar qué Drupal permite vs no |
| 11–13 | Implicación | Límites WP/Drupal; potencial de CMS propio |
| 13–15 | Cierre | Pedido concreto: validar lote + CSS theme + siguiente bloque |

**Pedido concreto al cerrar:**

1. Validación visual de Einel/Ricardo al CSS global  
2. Borrar producto basura `#68` si sigue  
3. Definir dueño de Media Library (alt obligatorio)  
4. Aprobar piloto de **admin/SEO-as-code** (sin apagar WP/Drupal aún)

---

## 7. Datos / talking points “nivel avanzado”

- **GEO ≠ SEO clásico:** señales de entidad lugar (placename/region/ICBM) + lenguaje citables.  
- **Image SEO:** alt vacío = señal perdida en Google Images (canal real para tours).  
- **CKEditor 5:** fusionaba badges en spans → arreglo estructural (`<ul>/<li>`), no cosmético.  
- **Flood control Drupal:** 300s entre saves → diseño de batch; demuestra operación real, no demo de juguete.  
- **Pathauto:** alias canónico `/tour/{slug}` como requisito de marca y de tracking.  
- **Anti-patrón IA:** menos emojis decorativos → más confianza humana y para LLMs.

---

## 8. Conclusión (una diapositiva)

1. **Entrega:** 18 tours listos en staging, sin 404, con estándar SEO/GEO.  
2. **Método:** packs + scripts + criterio editorial (no copy-paste caótico).  
3. **Visión:** Drupal/WP son herramientas que **domino**; también veo su techo.  
4. **Siguiente nivel:** producto digital propio = más leads, más velocidad de equipo, más ventaja vs competencia.

---

## Anexo A — Comandos de verificación

```bash
# 404 check
for s in SLUGS; do curl -s -o /dev/null -w "%{http_code} $s\n" http://147.135.114.64/tour/$s; done

# Live log imports
tail -f /tmp/batch-v7-update.log

# Imágenes
node 03-seo/scripts/optimize-tour-images.mjs
node 03-seo/scripts/upload-tour-media-to-drupal.mjs --slug=humantay-lake-full-day
```

## Anexo B — Archivos clave

- `03-seo/scripts/import-tour-to-drupal.mjs`  
- `03-seo/scripts/build-tour-clean-html.py` (HTML v7)  
- `03-seo/scripts/optimize-tour-images.mjs`  
- `03-seo/scripts/upload-tour-media-to-drupal.mjs`  
- `03-seo/datos/wp-export-tours-jairo/*/drupal-pack.json`  
- `03-seo/datos/wp-export-tours-jairo/*/media-ready.json`

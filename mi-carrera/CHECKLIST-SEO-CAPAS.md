# Checklist SEO por capas — mapa completo (para slides)

**Uso:** mostrar dominio del mapa; marcar qué aplica hoy en Drupal/WP vs qué queda bloqueado.

Leyenda: ✅ aplicado en lote Jairo · 🟡 parcial / depende del theme · ❌ no viable sin código/CMS propio

---

## A. On-page (contenido)

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| Title + meta description únicos | ✅ | ✅ |
| H1 único / headings limpios | 🟡 | ✅ tabs |
| URL canónica legible | 🟡 pathauto | ✅ `/tour/{slug}` |
| Copy útil (itinerario, includes, precio) | ✅ | ✅ |
| Internal linking sistemático | 🟡 | 🟡 |
| FAQ / bloques reutilizables tipados | ❌/plugin | ❌ |

## B. Técnico (crawl, index, velocidad)

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| Canonical / robots | módulo | ✅ |
| CWV control fino (LCP/CLS) | 🟡 theme | 🟡 |
| Redirects versionados + tests CI | ❌ | ❌ |
| Sitemap multi-idioma al deploy | 🟡 | 🟡 |
| hreflang sin huecos EN/ES/PT | 🟡 doloroso | ❌ |

## C. Media / Image SEO

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| Alt + Title + Name (3 campos) | ✅ Media | ✅ estándar |
| Filename semántico | manual | ✅ |
| Compresión / tamaño | manual | ✅ JPEG ≤1600 q82 |
| OG image automática | 🟡 | 🟡 |
| CDN + transforms | 🟡 hosting | ❌ |

## D. Structured data

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| Product/Offer | 🟡 módulo | 🟡 |
| TouristTrip / Trip completo | ❌ | ❌ |
| FAQPage / BreadcrumbList | 🟡 | 🟡 |
| Ratings limpios | 🟡 frágil | 🟡 |

## E. GEO / AI Overviews / LLMs

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| geo.region / placename / ICBM | metatag | ✅ |
| Lenguaje factual + entidad lugar | editorial | ✅ |
| Evitar patrón “contenido IA” | editorial | ✅ v7 |
| API tipada citables (precio/incluye) | ❌ | ❌ |

## F. Medición

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| GA4 / GSC | ✅ cuentas | ✅ infra |
| Eventos funnel → WhatsApp/lead | GTM | 🟡 pendiente |
| Alertas post-deploy | ❌ | ❌ |

## G. Operación de equipo

| Ítem | Drupal/WP | Lote Jairo |
|---|---|---|
| Estándar reproducible | ❌ tribal | ✅ packs/scripts |
| QA pre-publish (precio, alt, canonical) | ❌ | 🟡 scripts |
| Onboarding &lt;1 día | ❌ | 🟡 docs |

---

## Mensaje de cierre (1 frase)

> “El mapa SEO es grande. Drupal y WordPress solo dejan jugar unas capas.  
> Con un CMS propio a medida, el mismo equipo juega el mapa completo — y ahí se gana a la competencia.”

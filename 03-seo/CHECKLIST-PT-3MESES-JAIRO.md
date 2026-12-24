# Checklist PT — 3 meses (mínimo necesario)

**Rol:** SEO medio tiempo · bloque asignado + sitio ES (mismo Drupal, otro dominio/idioma)  
**Fuente tours:** `04-producto/datos/decision-fusion-9sep/TABLA-FINAL.csv` (10 sep: Planetarium → ELIMINAR)  
**Baseline numérico:** `03-seo/datos/BASELINE-GSC-MES1-JAIRO.csv`  
**Actualizado:** 11 sep 2026

---

## 1. Tus 12 principals (EN) — prioridad de esfuerzo

| Pri | Tour | Slug | Qué hacer (PT) |
|-----|------|------|----------------|
| **P0** | Machu Picchu Challenge 8D | `machu-picchu-challenge-8d` | SEO completo (canónica Desafío) |
| **P0** | Salkantay SKY 5D | `the-classic-salkantay-trek-5d` | SEO completo (canónica Salkantay) |
| **P0** | Maras / Moray / Salineras FD | `maras-moray-and-the-salineras-full-day` | SEO completo (canónica day) |
| **P0** | Machu Picchu Moderate 4D | `machu-picchu-moderate-4d` | SEO completo (candidato MP corto único) |
| **P1** | Salkantay SKY 4D | `salkantay-trek-4-days` | Liviano: meta + precio + link al 5D |
| **P1** | Spectacular Cusco 7D | `spectacular-cusco-7-days` | Liviano: completo básico, sin reescritura profunda |
| **P2** | Andean Wedding FD | `andean-wedding-full-day` | Solo campos correctos + meta; nicho |
| **EST** | Corpus Christi 4D | `cusco-corpus-christi` | No P0 fuera de mayo–junio |
| **HOLD** | Choquequirao 5D | `choquequirao-trek-5d` | No invertir hasta canónica tour vs blog |
| **HOLD** | Q’eswachaka FD | `qeswachaka-bridge-full-day` | No SEO EN; ES/BR solo si ventas pide |
| **HOLD** | Grand Deluxe Luxury Collection 5D | `grand-deluxe-…-luxury-collection-…` | Mantener ficha; no pelear vs 301 de hermanos |
| **HOLD** | Tour South Valley | `tour-south-valley-cusco` | No SEO; confirmar eliminar Ops/ES-PT |

**No potenciar:** Planetarium → 301 a City Tour (otro owner).  
Si el Sheet vivo / carpetas `Media_Web-PGT` discrepan de esta lista, gana el Sheet y actualiza esta tabla en 5 min.

---

## 2. Checklist Drupal por tour P0/P1 (una pasada)

Marca ☐ → ☑. Pegar HTML en **Source** (`</>`), `.ck.html` sin CSS inline.

| ☐ | Zona | Hecho cuando |
|---|------|--------------|
| ☐ | **Content** | Description + tabs Itinerary / Includes / Pricing (/ What to bring) OK |
| ☐ | **Price and sales** | Price from + USD + SKU + “per person”; coincide Ops/OTAS |
| ☐ | **Classification** | Destino + tipo existentes; duración/dificultad |
| ☐ | **Media and links** | 1 hero + 3–5 galería; Name/Alt/Title; WA + 2–3 tours relacionados |
| ☐ | **Metatags** | Page title + Description custom (no tokens `[anymerce…]`) |
| ☐ | **Alias** | `/tour/{slug}` (EN) o equivalente ES; si rota → ticket Einel/Ricardo |
| ☐ | **QA live** | H1 = intent; WA visible; mobile OK |

**Tiempo guía PT:** P0 ~60–90 min · P1 ~30–45 min · HOLD = 0 min SEO.

---

## 3. Secundarios tuyos (no “SEO project”)

| URL | Acción mínima |
|-----|----------------|
| Casa Andina / Inkaterra Deluxe | CTA/canonical → Luxury Collection; no optimizar |
| Incredible 2D / Express 3D | CTA → Moderate 4D |
| Wonder 13D | CTA → Spectacular Peru 10D (Liz) |
| Humantay FD / SV+Short 3D | Soft: link al principal del grupo; no pelear keyword |

---

## 4. Blogs — solo top CTR (bloque 4)

Baseline viejo (25 ago). **Re-exporta GSC** y llena el CSV. Mientras, orden de ataque sugerido:

| # | Prioridad | Por qué | URL |
|---|-----------|---------|-----|
| 1 | CTR | pos ~5.8, CTR roto | `/blog/things-to-do-in-machu-picchu/` |
| 2 | CTR | pos ~6.3, CTR roto | `/blog/museums-in-machu-picchu/` |
| 3 | Imp altas | ~10k impr / 0 clic | `/blog/what-is-the-best-time-to-travel-to-peru-machu-picchu/` |
| 4 | Imp altas | ~9k / 1 clic | `/blog/is-it-safe-to-go-to-peru/` |
| 5 | Imp altas | clima / timing | `/blog/climate-in-peru-best-time-to-travel/` |
| 6–10 | Según CSV | high impr + low CTR | rellenar tras export fresco |

Por blog: title + meta + H1 + intro + **2–4 links a tus P0** + alt. No reescribir 100 posts.

---

## 5. Sitio ES (Drupal mismo, dominio ES)

**Tu trabajo:** contenido/meta/precio/CTA de las LP que te pidan (hoy: ola Ads).  
**No tuyo:** DNS, hreflang técnico, theme.

| # | LP ES (Ads ola 2) | Slug orientativo |
|---|-------------------|------------------|
| 1 | Desafío MP 8D | `desafio-machu-picchu-8d` |
| 2 | Lima Colonial 7D | `lima-colonial-tierra-sagrada-de-los-incas-7-dias` |
| 3 | MP Clásico 5D | `machu-picchu-clasico-5d` |
| 4 | Perú Espectacular 10D | `peru-espectacular-10-dias` |
| 5 | MP + Humantay 6D | `machu-picchu-laguna-humantay-6-dias` |
| 6 | Salkantay SKY 5D | `camino-salkantay-sky-machu-picchu-5-dias` |
| 7 | Maras/Salineras | `salineras-maras-moray` |

Misma checklist Drupal §2 en idioma ES. Coordina con Lizet solo si la LP es Ads.

---

## 6. Ritmo semanal (~mañanas)

| Día | Acción |
|-----|--------|
| Lun | GSC 15 min → elige **2 URLs** (1 tour P0 o 1 blog CTR) |
| Mar–Jue | Drupal §2 + QA live |
| Vie | Anota clics/CTR en CSV · 3 bullets en `BITACORA.md` |

**Mes 1:** baseline CSV + 4 P0 EN “SEO-ready” + 2 blogs CTR + arranque 7 ES si Drupal ES ya existe.  
**Mes 2:** P1 + resto blogs top 10 + pulir ES Ads.  
**Mes 3:** re-export GSC vs Mes 1 · doblar 3–5 winners · 1 pág. antes/después.

---

## 7. Herramientas (solo estas)

| Diario | Semanal | No (salvo pedido puntual) |
|--------|---------|---------------------------|
| Drupal admin | GSC EN (+ ES) | pgt-web / cutover / DNS |
| Navegador QA | GA4 landings del lote | Vaultwarden / hosting |
| | Sheet TABLA FINAL | Theme CSS / Pathauto |
| | Drive/OTAS si precio dudoso | Reescribir catálogo entero |

---

## 8. Frase de alcance (copiable)

> Medio tiempo: principals P0/P1 de mi bloque + blogs top CTR + LP ES asignadas. Medición GSC del lote. Técnico Drupal/theme/redirects → Einel/Ricardo.

---

## 9. Cómo llenar el baseline (hoy / esta semana)

1. GSC → Rendimiento → Páginas → últimos **28 días** → Exportar.  
2. Filtra las URLs del CSV (tours + blogs).  
3. Copia clics / impr / CTR / posición media en columnas `m1_*`.  
4. Fecha en `fecha_baseline`.  
5. A los ~90 días: columnas `m3_*` y `%Δ clics`.

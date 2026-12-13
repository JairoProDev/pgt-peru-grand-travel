# Demo live — 4 sep 2026 (Jairo)

**Tesis:** WordPress ya rankea lo que no vende. Drupal ordena producto (y Einel ya importó blogs). El código (next.) es el techo: velocidad, WhatsApp medible, schema, tres idiomas. Mi lote no es “un tour y un blog”: es **bloque 3 = 18 tours** y **bloque 4 = 115 blogs**.

**No decir:** “next. ya trae clics de Google”. `next.` es **noindex**. GSC/GA4 = **www (WP)**.

**No decir:** “Drupal no tiene blogs”. Eso era el 29 ago. El **4 sep** Things MP (node 133) y Circuit 3 (node 251) responden 200 en `http://147.135.114.64/blog/{slug}`.

**No decir:** “Optimicé Things MP en WP y subió el CTR”. **No hay ventana GSC que lo pruebe.**

**No tocar:** DNS `www` / `@`.

**Proyectar:** abre `mi-carrera/presentacion-4sep.html` en Chrome → F11. Cómo: `COMO-PROYECTAR.md`  
**Guion letra por letra:** `mi-carrera/SLIDES-4SEP-SALA.md`  
**Prompt para el otro chat (Drupal a fondo):** `mi-carrera/PROMPT-CHAT-DRUPAL-MEJORAR-VS-WP.md`

---

## Asignación (Sheet `PGT_URLs_keywords_canibalizacion_2`)

| | Bloque | URLs | Baseline 25 ago 2026 |
|---|---|---:|---|
| Tours | 3 (Areli 1 · Lizet 2 · **Jairo 3** · Ricardo 4) | **18** | 18 clics · 19.734 impr · pos 39,2 · **0 en top 10** |
| Blogs | 4 (Ricardo 1 · Lizet 2 · Areli 3 · **Jairo 4**) | **115** | 32 clics · 99.857 impr · **83 con 0 clics** · 10 en top 10 ≈ 12k impr y ~8 clics (CTR ~0,07%) |

Fuente: `03-seo/BLOQUE-JAIRO.md` · `ANALISIS-BLOQUE-JAIRO-2026-08-25.md`.

**Lectura de sala (10 s):** el problema no es “no rankeamos”. Rankeamos **sin snippet que venda** y con **canibalización `/blog/slug/` vs `/blog/{cat}/slug/` en 115/115**. Einel exportó/importó blogs a Drupal; yo mejoro copy/UI/schema **en next.** y dejo la receta para que Drupal copie lo mismo (como ya copió el title de Things MP).

### 18 tours — mencionar 4, no recitar 18

Piloto con PSI en 3 stacks: **Salkantay SKY 5D**. Apoyar con volumen del sheet: Humantay (1.107 impr, pos 67,8), Planetarium (784, pos 20,6), MP Express 3D, Spectacular Cusco 7D. **No liderar con Belmond** (no es tu lote).

Lista completa: Humantay, South Valley, Q’eswachaka, Planetarium, Wonder 13D, Salkantay 4D, Salkantay SKY 5D, Choquequirao, Maras/Moray, Sacred Valley+Short Inca 3D, Incredible MP 2D, MP Express 3D, MP Moderate 4D, MP Challenge 8D, Spectacular Cusco 7D, Grand Deluxe Casa Andina, Grand Deluxe Inkaterra, Corpus Christi.

### 115 blogs — cluster P0 (demo 3)

| URL | Por qué | WP | Drupal 4 sep | next. (hoy) |
|-----|---------|----|--------------|-------------|
| Things to Do in Machu Picchu | **#1 del bloque:** 6.115 impr, pos 5,8, 1 clic | Jairo editó live 28 ago (Rank Math) | Title **ya copiado**; related = **Lima parks**; 0 schema; 0 tours | Guía 12 puntos + FAQ schema + 4 tours |
| Museums in Machu Picchu | 2.494 impr, pos 6,3 | Title Rank Math largo | Sigue `\| Travel guide` | Site Museum + Casa Concha + tours |
| Circuit 3 | 416 impr, pos 10,4; query pos 8,3 **0 clics** | Body scrape + title vago | H2 reales; **title aún WP** | Ticket 3A–3D + TuBoleto + WA |

Anti-ejemplos (diagnóstico, no héroes): `animals-of-peru`, Lima parks / “near me”, `there-snow-in-peru`.

---

## ¿Vale la pena mostrar el WordPress que editaste?

**Sí — como oficio y como spec. No como resultado de conversión.**

El 28 ago, en **https://www.perugrandtravel.com/blog/things-to-do-in-machu-picchu/** (WP **separado**: `/blog/wp-admin/`, post **18674**, Rank Math):

- Title 91 chars truncado → `12 Things to Do in Machu Picchu (2026 Guide)` (44)
- Meta genérica → keyword + 2026 + tickets
- H1 alineado; intro 2026; 4 tours internos; GSC **solicitar indexación** (Search Console decía que no reconocía la URL pese a impresiones del sheet)

**Qué no inventar:** export GSC EN **4–31 ago 2026** muestra esa URL con **1 impresión / 0 clics**. Demasiado pronto / indexación rara. El sheet del 25 ago (6.115/1) es **otro periodo**. Drupal ya usa tu title: **eso** es el win operativo (“dejé plantilla; Einel la pegó”). Próxima prueba: GSC lun+ vs baseline del sheet.

Frase: *“En www arreglé el snippet P0 y pedí indexación. Aún no hay CTR que defender. La prueba es que Drupal ya copia esa receta — el resto del lote todavía no.”*

---

## Las URLs de demo (memorizar)

### Tour — Salkantay SKY 5D · `the-classic-salkantay-trek-5d` · US$ 731

| Capa | URL | Qué mirar |
|------|-----|-----------|
| WP | https://www.perugrandtravel.com/tour/the-classic-salkantay-trek-5d/ | Plugins, PSI 55, LCP 6,8 s |
| Drupal | http://147.135.114.64/tour/the-classic-salkantay-trek-5d | Tabs + GEO; HTML ~350 KB; cache private; **0 JSON-LD**; canonical relativo |
| Código | https://next.perugrandtravel.com/tour/the-classic-salkantay-trek-5d/ | PSI 100, LCP 1,4 s, WA + schema |

GSC 4–31 ago: ficha ~7 impr. GA4 5 ago–1 sep: **13 sesiones** vs `/packages/` **540**.

### Blogs — abrir WP sucio vs next. limpio vs Drupal a medias

- WP Circuit 3: https://www.perugrandtravel.com/blog/machu-picchu-circuit-3/
- next. Circuit 3: https://next.perugrandtravel.com/blog/machu-picchu-circuit-3/
- next. Things MP: https://next.perugrandtravel.com/blog/things-to-do-in-machu-picchu/
- Drupal Things MP: http://147.135.114.64/blog/things-to-do-in-machu-picchu (title OK, related Lima)
- CMS: https://next.perugrandtravel.com/admin/

---

## Guion ~14 minutos (ya no 12)

| Min | Acción | Frase |
|-----|--------|--------|
| 0–1 | Lote | “Me tocó el bloque 3 y 4: **18 tours y 115 blogs**. Traje la lista completa y demuestro 2 tours + 3 blogs.” |
| 1–4 | Salkantay WP → Drupal → next. | Misma ficha, US$ 731. 55 → 13 → **100**. Drupal ordenó; el LCP 18 s y el schema 0 no venden. |
| 4–6 | WP Things MP | Oficio en producción. Snippet. Indexación. **Sin CTR que inventar.** Drupal ya copió el title. |
| 6–9 | Cluster blogs | Circuit 3 pos ~8, 0 clics. Drupal importó el body pero related de Things MP es **Parque del Amor**. En next. reconstruí Circuit 3 / Things / Museums: ticket, FAQ, 4 tours, WA. |
| 9–12 | Capas + Drupal vs WP | Canonical IP, robots permite indexar staging, 0 JSON-LD, 115 caníbales. Sistema: scripts + 301 + checklist. |
| 12–14 | Pedido | Einel: CSS + related + noindex IP. Editores: CMS 25 min. Ads a www. SEO como producto. |

---

## Números (fuente en la frase)

**PageSpeed Insights · mobile · 28 ago 2026 · Salkantay 5D**

| | WP | Drupal `/product/9` | Next |
|---|---:|---:|---:|
| Performance | 55 | 13 | **100** |
| LCP | 6,8 s | 18,2 s | **1,4 s** |
| CLS | 0,17 | 0,38 | **0** |

**GSC EN www · 4–31 ago 2026**

- Marca `peru grand travel` → **111 clics / 275 impr**
- `machu picchu tours` → ~0 clics / pos ~67
- Circuit 3 → **1 / 416**
- Salkantay ficha → **0 / 7**

**GA4 368486554 · 5 ago–1 sep:** page_view 4.099 · `whatsapp_click` **12** (GTM v2, 3 sep). Legacy `chat: 51946622318` = 91 — **no es el KPI**.

---

## Drupal 4 sep — decir esto, no el memo del 29 ago

**Mejoró:** blogs P0 existen; WA visible; pathauto `/tour/{slug}` y `/blog/{slug}`; Things MP title = spec Jairo.

**Sigue peor que WP / que next.:**

1. Canonical = IP o relativo  
2. Staging **indexable** (robots default)  
3. 0 JSON-LD  
4. Related Lima en el blog P0  
5. Cache `private, no-cache` · HTML 210–350 KB  
6. Circuit 3 / Museums: snippet Rank Math  
7. 115 URLs con categoría sin 301 masivo en Drupal  

**Tu diferenciador vs los otros 3:** ellos van a pegar copy. Tú llevas **QA + 301 + schema + related comercial + noindex staging**. Frase: *el contenido se migra a mano; yo automatizo que el SEO no se rompa.*

---

**Pedido al cerrar:** no hay. La mesa es mostrar el trabajo. Las herramientas quedan en el repo (manual de medios, `media:audit`, CSV 301, clipboard). Si preguntan qué sigue, el checklist de cutover — sin asignar tareas en voz alta.

# Gaps: Drive 2026 vs web actual (EN pgt-web + WP ES/PT/IT)

Snapshot 2026-09-02

## Qué hay que actualizar (prioridad)

### P0 — Precios y categoría hotelera

La web EN publica **un** `priceFrom` por tour, scrapeado de WP, que **no coincide** con TURISTICO doble 2026 del cotizador (casi siempre la web es más cara). Hasta confirmar con Cristina/Ricardo qué categoría se vende online, **no tocar precios a ciegas**.

Acción: tabla en `PRECIOS-Y-FORMULA.md` → validación humana → entonces `precios:apply`.

### P0 — Mix incompleto por idioma

- **ES WP** tiene 61 tours; Drive ES es el catálogo más corto. Riesgo: páginas ES huérfanas (producto que ya no se cotiza 2026) o al revés.
- **PT WP** tiene 54 `/pacote/` y Drive PT tiene extras (Réveillon, pícnic, mistico, casamento) que EN no replica igual.
- **IT WP** 33 tours **sin fuente Drive** en esta carpeta.

### P1 — Copy / itinerario / includes

Los JSON EN vienen del scrape WP (a veces HTML sucio, precios 2024/25, includes por día). El cotizador 2026 tiene el **día a día operativo real** (transfers, entradas, hoteles). Hay que reescribir itinerario + includes desde el xlsx TURISTICO, y el narrativo desde el PPTX del idioma.

Treks: Drive solo PPTX → el itinerario web scrapeado es la única prosa hasta extraer slides.

### P1 — Day tours

Deck EN/ES se llama **2024**. Deck PT **2026**. La web EN sigue vendiendo city tour, Maras, Rainbow, etc. con precios scrape. El sheet OTAS (capa A) cubre ~10 day tours PT, no el catálogo EN.

### P2 — Luxury quote-only

Belmond / Inkaterra / Casa Andina / Luxury Collection / Andean Explorer están en Drive EN con cotizador, pero la web los deja en quote-only (`priceFrom` 0). Decisión: publicar desde o seguir cotizando a mano.

### P2 — Productos web SIN carpeta modelo 2026

Estos slugs EN existen en pgt-web y **no** tienen familia en PAQUETES MODELO (viven en day-tour decks, otra carpeta, o son estacionales):

- `amazon-rainforest-4d` — ≫ Discover the Magic of the Amazon Rainforest (4 days) · web $0
- `amazon-rainforest-express-3d` — Amazon Rainforest Express 3 days – Peru Grand Travel · web $0
- `andean-wedding-full-day` — Traditional Andean Wedding Ceremony in Chinchero · web $299
- `atv-rainbow-mountain` — Rainbow Mountain ATV Adventure Full Day · web $170
- `ausangate-7-lakes-day-trip` — Ausangate 7 Lakes Full-Day Tour from Cusco · web $90
- `challenge-of-the-incas-15d` — Challenge of the Incas 15 days – Peru Grand Travel · web $0
- `city-tour-in-cusco` — ▷ Cusco City Tour - 1 day tour · web $60
- `condor-canyon-cusco-full-day` — ▷ The CONDOR CHONTA CANYON in Cusco Peru & Tour of 1 day · web $0
- `cusco-corpus-christi` — 4-Day Corpus Christi Festival in Cusco, Peru · web $0
- `cusco-planetarium` — Cusco Planetarium Experience - Peru Grand Travel · web $50
- `cusco-rafting-and-zipline` — CUSCO RAFTING and Zipline adventure in Cusco Peru · web $0
- `dome-piuray-lagoon` — ▷ Dome on the Piuray Lagoon is Unforgettable Experience · web $0
- `holy-week-in-cusco` — Cusco Holy Week 2026 with 6-Day Cultural Experience · web $0
- `humantay-lake-full-day` — Humantay Lake Full-Day Tour from Cusco · web $90
- `inca-jungle-combined-7d` — Inca Jungle Combined 7 days – Peru Grand Travel · web $0
- `maras-moray-and-salineras-atv-tour` — Maras & Moray ATV Tour Full Day from Cusco · web $120
- `maras-moray-and-the-salineras-full-day` — Maras, Moray & Salt Mines Tour from Cusco · web $60
- `moche-route-chiclayo-and-trujillo-5d` — ≫ The Moche Route tour: Chiclayo and Trujillo 5 days · web $0
- `palccoyo-rainbow-mountain-full-day` — Palccoyo Rainbow Mountain Full-Day Tour from Cusco · web $90
- `qeswachaka-bridge-full-day` — Q’eswachaka Bridge Full-Day Tour from Cusco · web $90
- `rainbow-mountain-full-day` — Rainbow Mountain ATV Full-Day Tour from Cusco · web $90
- `sacred-valley-of-the-incas-tour` — Sacred Valley of the Incas Tour · web $80
- `super-sacred-valley-tour` — Sacred Valley of the Incas Tour · web $80
- `tour-by-bike-maras-moray-and-salineras` — Maras & Moray Bike Tour from Cusco · web $220
- `tour-south-valley-cusco` — South Valley in Cusco: Discover Hidden Gems · web $60
- `tour-waqrapukara-cusco` — Tour Cusco - Waqrapukara - Cusco · web $90

### P2 — Familias Drive sin página web EN

- `mp-5d-reveillon` 5D Reveillon em Machu Picchu — Solo PT (Año Nuevo). Publicado en WP PT
- `lepavin-8d` 8D Desafio Machupicchu By Lepavin — Cotizador B2B PT (agencia Lepavin)
- `deluxe-belmond-train-6d` — — No slug web 1:1
- `day-tours-cusco` Passeios avulsos - Cusco - 2026 — Deck agrupado; PT dice 2026, EN/ES 2024
- `exp-mistico-10d` 10D PERU MISTICO — Carpeta Experiencia; WP PT tiene peru-mistico-10-dias
- `exp-casamento-8d` 8d Lima Colonial … com Casamento Andino — WP PT lima-colonial-…-casamento-andino-8-dias
- `exp-terapia-8d` 8d Machupicchu com Terapia — Add-on sobre Desafio 8D
- `exp-llamas` caminata con llamas + piquene andino.xlsx — Add-on de pícnic/llamas; no es el wedding
- `exp-pachamama` ritual de pachamama.xlsx — Add-on

## SEO / GEO / conversión (qué está mal hoy)

| Problema | Dónde | Impacto |
|----------|-------|---------|
| Un solo precio, sin categorías hotel | JSON `priceFrom` | Usuario no ve ECONÓMICO→LUJO; ventas cotiza otra cosa |
| Includes scrapeados sucios / HTML residual | tours JSON | GEO/SEO pobre, desconfianza |
| Itinerario WP ≠ día operativo 2026 | especialmente circuitos largos | Bounce + WhatsApp de corrección |
| Hubs listan slugs que Drive ya no empuja igual | `/packages/` | Cannibalización y expectativa falsa |
| ES/PT WP desfasados vs Drive | 3 CMS distintos | Keywords ganadas apuntan a ficha vieja |
| IT sin modelo 2026 | viaggiomachupicchu.it | Traducción fantasma |
| Day tours EN deck 2024 | PPTX | Precio/entradas BTG 2026 no reflejados |
| 47 copias Excel | Drive | Alguien cotiza la copia vieja |
| Treks sin xlsx | Inca Trail etc. | No hay precio 2026 reconstruible aquí |
| Amazon 9D/13D web quote-only o precio inflado | Inkaterra lodge | Δ grande Drive vs web ( lodge mal costado en Excel) |

## Paridad de URLs (conteo)

| Mercado | Dominio | Tours sitemap | Fuente Drive |
|---------|---------|---------------|--------------|
| EN | perugrandtravel.com | 69 | PROGRAMAS EN INGLES + pgt-web 70 JSON |
| ES | viajesmachupicchutours.com | 61 | PROGRAMAS EN ESPAÑOL (más corto) |
| PT | machupicchupacotes.com | 54 `/pacote/` | PROGRAMAS EN PORTUGES (más extras) |
| IT | viaggiomachupicchu.it | 33 | **No está en PAQUETES MODELO** |

Lista PT: `manifest/pt-tour-sitemap.json`. ES/EN: `manifest/sitemaps-urls.json`.


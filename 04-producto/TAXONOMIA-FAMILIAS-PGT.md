# Taxonomía de familias PGT — catálogo empresa

**Fecha:** 8 sep 2026  
**Para:** Ventas · Marketing/Ads · SEO · Ops · Drupal/Next · Clever/Elizabeth  
**Objetivo:** Un mismo mapa para cotizar, anunciar, rankear y migrar — sin 589 nombres sueltos ni 73 URLs rivales.  
**Leyenda de la tabla (columnas, roles, idiomas):** [`LEYENDA-TABLA-TAXONOMIA.md`](./LEYENDA-TABLA-TAXONOMIA.md)

> **Idioma:** la taxonomía es **empresa / multi-idioma**. Si en Sheets ves `title` y `slug` en inglés, es porque el listado de 73 tours salió del catálogo **EN** (`perugrandtravel.com`). El mismo `familia_id` cubre ES y PT (Desafío = Challenge = Desafio).

---

## 1. Cómo se organiza (4 niveles)

```
LÍNEA (macro)          →  menú web, carpetas Drive, reporting Clever
  └─ FAMILIA           →  nombre único en BBDD / cotizador / Ads / dueño SEO
       └─ SKU canónico →  1 URL web (+ deck PAQUETES MODELO)
            └─ VARIANTE / CUSTOM →  días, hotel, add-on; NO nueva URL
```

| Nivel | Ejemplo | Quién lo usa |
|-------|---------|--------------|
| **Línea** | Circuitos Perú multi-destino | Menú, hubs, reportes |
| **Familia** | `DESAFIO_MACHU_PICCHU` | BBDD Lizet, WhatsApp, Ads, SEO owner |
| **SKU** | Challenge 8D → `/tour/machu-picchu-challenge-8d` | Ficha web, Drupal |
| **Custom** | “Desafío 10D + Maras SEM HOTEL” | Solo cotización / fila BBDD con familia fija |

**Regla de oro:** el agente puede escribir el programa como quiera en el chat; en la **BBDD** y en el **cotizador** elige siempre la **familia** de la lista. Si no encaja, `CUSTOM_OTRO` + nota — no inventar familia nueva cada vez.

---

## 2. Líneas (8) — mapa de toda la oferta

| Cód. | Línea | Qué es (español claro) | Canal típico |
|------|-------|------------------------|--------------|
| **A** | Circuitos Perú (Lima + Andes ± costa/lago) | Viajes 7–16 días que empiezan en Lima o recorren varias regiones | Agentes / paquetes |
| **B** | Circuitos Cusco & Machu Picchu | 2–8 días enfocados en Cusco/MP (sin Lima o Lima mínima) | Agentes + web |
| **C** | Treks | Caminatas multi-día (Inca Trail, Salkantay, etc.) | Agentes + OTAs trek |
| **D** | Day tours Cusco | Salidas 1 día desde Cusco | **OTAs** + add-on agentes |
| **E** | Costa & otros day | Ballestas, Huacachina FD, norte puntual | OTAs / add-on |
| **F** | Lujo | Misma ruta, hotel marca (Belmond, Inkaterra…) | Agentes high-end |
| **G** | Estacionales & especiales | Inti Raymi, Corpus, Semana Santa, Réveillon, boda andina | Campaña calendario |
| **H** | Extensiones | Amazonía, Huaraz, Moche — solos o pegados a un circuito | Add-on / nicho |

---

## 3. Familias canónicas (lista maestra)

Cada familia tiene: **ID estable** · **nombre comercial ES/EN/PT** · **SKU web canónico** · **prioridad** · **qué hacer con hermanas**.

Prioridad: **P0** = empujar siempre · **P1** = vivo · **P2** = consolidar/secundario · **P3** = aparcar SEO / solo cotizador · **EST** = solo temporada.

### A — Circuitos Perú multi-destino

| ID familia | Nombre corto | SKU / URL canónica (propuesta) | Prioridad | Notas empresa |
|------------|--------------|--------------------------------|-----------|---------------|
| `LIMA_TIERRA_SAGRADA` | Lima Colonial + Tierra Sagrada | `/tour/colonial-lima-and-sacred-land-of-the-incas-7d` | **P0** | #2 volumen BBDD (~115+ en variantes Lima Colonial). 7D base; 8–9D = custom. |
| `LIMA_HUACACHINA_TIERRA_SAGRADA` | Lima + Huacachina + Tierra Sagrada | `/tour/colonial-lima-huacachina-and-sacred-land-of-the-incas-9-days` | **P0** | Familia hermana con oasis; no fusionar con la anterior en nombre BBDD. |
| `PERU_ESPECTACULAR` | Perú Espectacular | `/tour/spectacular-peru-10d` | **P0** | Circuito largo “estándar” (~92+25 paq). **Una** URL larga estrella. |
| `PERU_WONDER_LARGO` | Wonder / Maravilhoso | → redirige o secundario a Espectacular **o** 1 SKU 12–13D si Ops insiste | **P2** | Consolidar con Espectacular a nivel mensaje SEO. |
| `ORIGENES_ANDES` | Orígenes / Mysteries of the Andes | Secundario vs Espectacular | **P2** | Mismo arquetipo “Perú completo largo”. |
| `ENCUENTRO_INCAS` | Encuentro de los Incas | `/tour/inca-encounters-8d` | **P1** | Vive en BBDD; no mezclar con Challenge. |
| `GASTRONOMICO_PERU` | Gastronómico e histórico | Solo si Ops lo vende activo | **P2** | Candidato a contenido/experiencia, no segundo Espectacular. |

### B — Circuitos Cusco & Machu Picchu

| ID familia | Nombre corto | SKU canónico | Prioridad | Notas |
|------------|--------------|--------------|-----------|-------|
| `DESAFIO_MACHU_PICCHU` | Desafío / Challenge | `/tour/machu-picchu-challenge-8d` | **P0 #1** | ~452+ paq solo “DESAFIO…”; total familia Challenge ≫. Canónica **7/8D**. Extreme / 11D / 15D = **variante**, no familia nueva. |
| `MP_CLASICO` | Machu Picchu Clásico | `/tour/classic-machu-picchu-5d` | **P0** | ~118 paq “Clasico”; fuerte en web. No confundir con Challenge. |
| `MP_HUMANTAY` | MP + Laguna Humantay | `/tour/machu-picchu-humantay-lake-6d` | **P0** | ~75 paq. Paquete 6–7D. |
| `MP_COLORIDA` | MP + Montaña Colorida | SKU 6D Rainbow package (definir 1) | **P1** | Add-on frecuente; 1 familia, no 5 nombres. |
| `MP_CORTO` | Machu Picchu corto (2–4D) | **Elegir 1:** preferencia BBDD 2025 → Moderate `/tour/machu-picchu-moderate-4d` | **P1** | Fusionar Incredible + Express + Moderate en **una** familia BBDD `MP_CORTO`. |
| `CUSCO_ESPECTACULAR` | Cusco Espectacular | `/tour/spectacular-cusco-7-days` | **P1** | Circuito regional Cusco (~23 paq). |
| `MP_FULL_DAY` | Machu Picchu Full Day | `/tour/machu-picchu-full-day` | **P0** (OTA) | ~73+14 paq FD; canal day + agentes. |
| `SV_MP_CORTO` | Valle Sagrado + MP (2D) | 1 SKU (hoy hay varios) | **P1** | Distinto de day tour SV solo. |
| `MP_EXPERIENCIA` | Experiencia / Picnic / Inolvidable / Incredible Exp. | 1 SKU o absorber en Challenge/Clásico | **P2** | Hoy 4 URLs casi iguales — consolidar. |
| `FASCINANTE_ANDES` | Fascinante aventura / challenge Andes | Revisar vs Challenge | **P2** | BBDD tiene volumen con ese nombre; **alias comercial** de Challenge o familia propia si Ops lo vende distinto. |

### C — Treks

| ID familia | Nombre corto | SKU canónico | Prioridad | Notas |
|------------|--------------|--------------|-----------|-------|
| `INCA_TRAIL_CLASICO` | Camino Inca 4D (y 7D transfers) | `/tour/classic-inca-trail-4d` | **P0** | Regulado. 7D = mismo producto + transfers, no otra familia. |
| `INCA_TRAIL_CORTO` | Short Inca / Trilha Curta | `/tour/short-inca-trail-2d` | **P0** | Canónica 2D. El 3D SV+Short = variante o SKU secundario. |
| `SALKANTAY` | Salkantay SKY | `/tour/the-classic-salkantay-trek-5d` | **P0** | 5D canónico; 4D hermano; 2D Humantay+Salk = producto corto relacionado. |
| `LARES` | Lares Trek | `/tour/lares-trek-4d` | **P1** | |
| `INCA_JUNGLE` | Inca Jungle | `/tour/inca-jungle-trek-4d` | **P1** | 7D combined = variante. |
| `CHOQUEQUIRAO` | Choquequirao | Tour o blog canónico (decidir Ops) | **P3** | 0 paq BBDD match; no P0 SEO. |
| `AUSANGATE_DAY` | Ausangate 7 lagunas | Day hike | **P1** | Day, no trek multi-día. |

### D — Day tours Cusco

| ID familia | Nombre corto | SKU canónico | Prioridad | Notas |
|------------|--------------|--------------|-----------|-------|
| `CITY_TOUR_CUSCO` | City Tour | `/tour/city-tour-in-cusco` | **P0** OTA | Top OTAs. |
| `VALLE_SAGRADO_FD` | Valle Sagrado FD | 1 de: Super SV / SV of the Incas | **P0** OTA | Consolidar 3 URLs → **1**. |
| `MARAS_MORAY` | Maras · Moray · Salineras | `/tour/maras-moray-and-the-salineras-full-day` | **P0** | ATV y bici = **modo** (variante), misma familia. |
| `HUMANTAY_FD` | Humantay Lake FD | `/tour/humantay-lake-full-day` | **P1** | Entrada; CTA a `MP_HUMANTAY`. |
| `RAINBOW_FD` | Montaña de Colores FD | `/tour/rainbow-mountain-full-day` | **P0** | Palccoyo = hermano (misma familia o sub-SKU). ATV = modo. |
| `SOUTH_VALLEY` | Valle Sur / Tipón | Aparcar o 1 ficha | **P3** | |
| `QESWACHAKA` | Q’eswachaka | Cotizador | **P3** | |
| `PLANETARIUM` | Planetarium | Cotizador | **P3** | |
| `AVENTURA_DIA` | Condor / Rafting / Zipline / Waqra / Dome | 1 hub “Adventure day” + fichas si venden | **P2** | No 5 prioridades iguales. |

### E — Costa & otros

| ID familia | SKU | Prioridad |
|------------|-----|-----------|
| `BALLESTAS_HUACACHINA_FD` | `/tour/ballestas-huacachina-islands-full-day` | **P1** |
| `MOCHE_NORTE` | Moche 5D | **P2** / nicho |

### F — Lujo

| ID familia | Regla | Prioridad |
|------------|-------|-----------|
| `LUJO_CUSCO_MP` | **Un** Grand Deluxe Cusco+MP 5D canónico (hotel = opción de cotización, no 4 URLs) | **P1** catálogo / **P3** SEO múltiple |
| `LUJO_BELMOND_TREN` | Belmond Andean Explorer 10D | **P1** si se vende |
| `LUJO_LIMA_CUSCO` | Grand Deluxe 7D Lima+Cusco | **P1** |

Hotel (Casa Andina / Inkaterra / Belmond / Luxury Collection) = **atributo**, no familia distinta.

### G — Estacionales & especiales

| ID familia | Uso | Prioridad |
|------------|-----|-----------|
| `INTI_RAYMI` | Landing ~mayo–jun | **EST** |
| `CORPUS_CHRISTI` | Landing junio | **EST** |
| `SEMANA_SANTA` | Landing | **EST** |
| `REVEILLON_MP` | Landing dic | **EST** |
| `BODA_ANDINA` | Experiencia / wedding | **P2** |
| `ROMANCE` | Peru Private Romance | **P2** (unir copy duplicado) |

### H — Extensiones

| ID familia | SKU | Prioridad |
|------------|-----|-----------|
| `AMAZONIA` | `/tour/amazon-rainforest-4d` (3D = express hermano) | **P1** |
| `AMAZON_CIRCUITO` | Peru + Amazon 9D | **P1** |
| `HUARAZ_TESOROS` | Hidden Treasures + Huaraz | **P2** consolidar 1 largo |
| `SHORT_INCA_AMAZON` | Short Inca + Amazon 8D | **P2** (combo; dueño = trail o amazon) |

---

## 4. Diagrama mental (para Clever / Elizabeth)

```
CLIENTE BUSCA / AGENTE COTIZA
        ↓
   ¿Qué línea?  →  A Circuitos Perú | B Cusco-MP | C Trek | D Day | F Lujo | G Fecha | H Extensión
        ↓
   FAMILIA (lista cerrada)  →  ej. DESAFIO_MACHU_PICCHU
        ↓
   SKU web (1 página)       →  Challenge 8D
        ↓
   Custom (días/hotel/add-on) →  solo en cotización y BBDD (misma familia)
```

---

## 5. Cómo usa cada área la misma taxonomía

| Área | Qué hace |
|------|----------|
| **Ventas / agentes** | Al cerrar venta: eligen **ID familia** + escriben detalle libre. Dejan de crear “Desafio”, “DESAFIO”, “Challenge”, “Desafío Extremo” como si fueran productos distintos sin mapear. |
| **Lizet / BBDD** | Columna `PROGRAMA/sin dias` = **nombre canónico de familia** (o ID). Pivot y reportes por familia, no por typo. |
| **Marketing / Ads** | 1 campaña por familia P0; creativos apuntan al SKU canónico. |
| **SEO** | 1 URL canónica por familia P0/P1; hermanas noindex/301 o “soporte”. Blogs enlazan a la canónica. |
| **Ops / permisos** | Treks regulados (`INCA_TRAIL_*`) marcados; no mezclar con Challenge. |
| **Drupal / Next** | Content type Tour: campos `linea`, `familia_id`, `sku_canonico`, `prioridad`. Menú = líneas. |
| **Drive PAQUETES MODELO** | Carpetas = líneas; subcarpetas = familia; archivos EN/ES/PT del SKU canónico. |

---

## 6. Nombres canónicos para BBDD (copiar)

Usar **exactamente** estos (ES) en `PROGRAMA/sin dias`; EN/PT como alias en hoja de mapeo:

1. Desafío Machu Picchu  
2. Lima Colonial y Tierra Sagrada  
3. Lima Colonial Huacachina y Tierra Sagrada  
4. Perú Espectacular  
5. Machu Picchu Clásico  
6. Machu Picchu + Humantay  
7. Machu Picchu + Colorida  
8. Machu Picchu Corto  
9. Machu Picchu Full Day  
10. Cusco Espectacular  
11. Encuentro de los Incas  
12. Camino Inca Clásico  
13. Camino Inca Corto  
14. Salkantay  
15. Valle Sagrado Full Day  
16. City Tour Cusco  
17. Maras Moray Salineras  
18. Humantay Full Day  
19. Montaña de Colores Full Day  
20. Amazonía  
21. Ballestas Huacachina  
22. Lujo Cusco Machu Picchu  
23. Estacional (Inti Raymi / Corpus / …) — o familia EST específica  
24. Otro / Custom (revisión semanal)

---

## 7. Mapeo rápido: URLs web → familia (73 tours)

Ver CSV: `04-producto/datos/TAXONOMIA-FAMILIAS-PGT-MAPEO-73.csv` (generado junto a este doc).

Resumen de consolidaciones críticas:

| Hoy (problema) | Familia correcta | Acción |
|----------------|------------------|--------|
| Challenge 8D + Extreme + 15D + Fascinating Andes | `DESAFIO_MACHU_PICCHU` | 1 canónica 8D |
| Incredible + Express + Moderate | `MP_CORTO` | 1 canónica (Moderate) |
| 4–6 Grand Deluxe por hotel | `LUJO_CUSCO_MP` | 1 URL + hotel en cotización |
| Maras FD + ATV + Bike | `MARAS_MORAY` | 1 canónica FD |
| 3 Sacred Valley day | `VALLE_SAGRADO_FD` | 1 canónica |
| Espectacular 10D + Wonder 13D + Origins + Wonderful | `PERU_ESPECTACULAR` (+ 1 largo máx.) | No 4 P0 |
| Humantay FD + MP+Humantay 6D | `HUMANTAY_FD` + `MP_HUMANTAY` | Dos familias enlazadas |
| Rainbow + Palccoyo + ATV | `RAINBOW_FD` | 1 familia, modos |

---

## 8. Qué NO es una familia

- Un typo (“SPECTACULAR PERO”)  
- Un número de días distinto del mismo viaje  
- Un hotel distinto en la misma ruta  
- “SEM HOTEL” / “com Maras”  
- Un idioma (EN/ES/PT) — mismo producto, tres decks  

Esos van en campos: `dias`, `hotel`, `addons`, `idioma_deck`.

---

## 9. Rollout sugerido (sin frenar Drupal)

| Paso | Quién | Cuándo |
|------|-------|--------|
| 1. Aprobar esta lista de familias P0/P1 | Clever + Elizabeth + Lizet | 1 reunión |
| 2. Hoja de mapeo BBDD: nombre viejo → ID familia | Lizet | 1–2 días |
| 3. SEO: marcar canónica en Drupal (campo familia) | 4 SEOs en su bloque | Esta semana |
| 4. Ads: pausar o redirigir creativos a canónicas | Lizet | En paralelo |
| 5. No reasignar bloques SEO aún | — | Opcional después |

---

## 10. Relación con informes SEO Jairo

- Keep/Cut del bloque 3 sigue siendo válido: Challenge, Salkantay, Humantay FD, Maras, SV+Short = P0 de **su** lote dentro de esta taxonomía.  
- Esta taxonomía es **empresa**; el scorecard de Jairo es **ejecución de su pedazo**.  
- Guía mesa: `03-seo/datos/wp-export-tours-jairo/GUIA-MESA-CLEVER-ELIZABETH-8SEP.md`

---

*Basado en: BBDD paquetes Lizet 2024–2026 · matrix ventas extracto · 73 tours Sheet. Ajustar IDs si Ops tiene nombres internos distintos — la estructura de 4 niveles no cambia.*

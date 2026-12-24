# Leyenda de la tabla — Taxonomía familias paquetes

**Para:** quien abre la hoja `tanonomia familias paquetes` / CSV de mapeo  
**Fecha:** 8 sep 2026

---

## 1. ¿Está enfocado en inglés?

**No.** La taxonomía es **dato general de empresa** (idioma-neutral).

| Columna | Idioma que ves | Por qué |
|---------|----------------|---------|
| `linea_nombre`, `notas`, prioridades | Español | Pensado para Clever/Elizabeth/ventas en oficina |
| `familia_id` | Código técnico (INGLÉS_SNAKE) | ID estable en sistemas; **no** es el nombre que ve el cliente |
| `slug`, `title` | **Inglés** | Salen del catálogo web **EN** (`perugrandtravel.com`) — Sheet de 73 tours con el que trabajó SEO. **No** significa que la familia sea “solo EN”. |

**Misma familia en los 3 mercados:**

| Familia (ID) | EN (web) | ES (ventas/web) | PT (BBDD / web) |
|--------------|----------|-----------------|-----------------|
| `DESAFIO_MACHU_PICCHU` | Machu Picchu Challenge | Desafío Machu Picchu | Desafio Machu Picchu |
| `PERU_ESPECTACULAR` | Spectacular Peru | Perú Espectacular | Peru Espetacular |
| `INCA_TRAIL_CORTO` | Short Inca Trail | Camino Inca corto | Trilha Inca Curta |
| `RAINBOW_FD` | Rainbow Mountain | Montaña de Colores | Montanha Colorida |

Drive ya lo separa así: `PROGRAMAS EN INGLES` · `… ESPAÑOL` · `… PORTUGUES` = **mismos productos**, tres decks.

---

## 2. Diferencias entre idiomas (lo que sí encontramos)

| Tema | Qué pasa | Implicación |
|------|----------|-------------|
| **Dónde se vende más (BBDD Lizet)** | Muchos nombres están en **portugués** (Desafio, Trilha, Vale Sagrado, Espetacular…) | El volumen comercial fuerte hoy es mercado **PT/BR**; la taxonomía debe unir PT+ES+EN al mismo `familia_id` |
| **Dónde está el catálogo SEO que mapeamos** | 73 URLs del Sheet = dominio **EN** | La tabla muestra titles EN; en ES/PT hay (o habrá) URLs hermanas en otros dominios |
| **Nombres en BBDD** | Mismo viaje escrito 10 formas (DESAFIO / Desafio / Challenge / Extremo…) | Por eso existe `familia_id`: para dejar de contar “productos distintos” que son el mismo |
| **Drive PAQUETES MODELO** | 3 carpetas de idioma, a veces duplicados “Copia de…” | Misma familia → 3 archivos (EN/ES/PT), no 3 familias |
| **Canales** | EN: web PGT + Drupal. ES/PT: WP satélite. OTAs a menudo EN/day tours | Day tours (línea D) pesan más en OTA; circuitos (A/B) en agentes PT |
| **Lo que NO implica** | Que un tour “en inglés” sea distinto del “en portugués” | Si el itinerario base es el mismo → **una familia** |

**Resumen:** la tabla no es “estrategia solo EN”. Es el **esqueleto común**; EN es solo el listado de URLs que teníamos completo al mapear.

---

## 3. Qué es cada columna de la tabla

| Columna | Qué significa | Para qué sirve |
|---------|---------------|----------------|
| `rank` | Posición en el ranking viejo de clics GSC (Sheet 25 ago) | Solo contexto histórico del reparto SEO; **no** es ranking de ventas |
| `owner` / `owner_seo_actual` | Quién tiene esa URL en el bloque SEO (Areli/Lizet/Jairo/Ricardo) | Carga de migración; **no** decide la familia |
| `linea_cod` | Letra A–H | Agrupa en menú / reportes / carpetas |
| `linea_nombre` | Nombre de esa línea en español | Explicar a jefes qué tipo de producto es |
| `familia_id` | Código de la **familia comercial** | Lo más importante: BBDD, Ads, SEO canónico |
| `prioridad` | P0 / P1 / P2 / P3 / EST | Cuánto empujar (web, ads, Drupal) |
| `rol_sku` | Rol de **esta URL** dentro de su familia | Si es la página oficial o una hermana |
| `slug` | Parte de la URL EN | Identificar la ficha web |
| `title` | Título marketing EN de esa ficha | Lectura humana |
| `notas` | Comentario interno | Por qué ese rol/prioridad |

---

## 4. Qué implica cada `rol_sku`

| Rol | Significado en español | Qué hacer en la práctica |
|-----|------------------------|---------------------------|
| **canonico** | Esta es la **página oficial** de la familia | SEO fuerte, Ads apuntan aquí, Drupal prioridad, enlaces internos hacia aquí |
| **hermano** | Mismo producto con variación útil (ej. Salkantay 4D vs 5D; Palccoyo vs Rainbow) | Existe; menos esfuerzo; tabla “elige 4 o 5” / “Vinicunca o Palccoyo” |
| **variante** | Misma familia, otra duración o intensidad (Challenge 15D, Extreme) | Cotización sí; **no** P0 SEO paralelo al canónico |
| **variante_hotel** | Misma ruta, otro hotel de marca (Casa Andina / Inkaterra / Belmond…) | Hotel = opción en cotizador; no 4 URLs SEO |
| **modo** | Misma atracción, otro medio (Maras a pie / ATV / bici) | Una canónica (suele ser FD a pie); modos secundarios |
| **combo** | Junta dos familias (Short Inca + Amazon) | Dueño claro; no inventar tercera familia |
| **soporte** | Apoyo (aventura suelta, gastronómico…) | Catálogo vivo, sin pelear al P0 |
| **consolidar** | Sobran páginas parecidas → fusionar mensaje hacia el canónico | Dejar de invertir SEO; 301/noindex o copy que manda al canónico |
| **aparcar** | Casi no vende / no hay demanda | Cotizador OK; SEO/Drupal no prioritario |
| **estacional** | Solo en fechas (Inti Raymi, Corpus…) | Landing de campaña; no ficha “todo el año” P0 |
| **duplicado** | Misma ficha repetida (slug copy) | Borrar o unificar |
| **alias_o_variante** | Nombre comercial dudoso (ej. Fascinante Andes ≈ Challenge?) | Ops decide: alias de Desafío o familia propia |
| **canonico_propuesto / canonico_candidato** | Propuesta nuestra aún no firmada por Ops | Validar en mesa (ej. Moderate como corto; Super SV como FD) |

---

## 5. Cómo se decidió la `prioridad`

No es “me gusta más”. Criterio cruzado:

| Prioridad | Criterio | Ejemplos |
|-----------|----------|----------|
| **P0** | Alto volumen BBDD **o** top OTA **o** trek/marca regulada que la empresa debe tener impecable | Desafío, Lima+TS, Espectacular, MP Clásico, MP+Humantay, City/SV/Maras/Rainbow, Inca Trail, Salkantay 5D, MP Full Day |
| **P1** | Se vende o se cotiza de forma estable; merece ficha buena, no el máximo esfuerzo | Cusco Espectacular, Humantay FD, Amazon, Lares, Lujo (1 SKU), MP Corto (1) |
| **P2** | Secundario, consolidar, o nicho | Wonder/Origins, Experiencia/Picnic×N, Adventure day sueltos, combos raros |
| **P3** | Casi 0 en BBDD 2024–2026 o duplicado de lujo | Q’eswachaka, Planetarium, Choque, South Valley, Deluxe hotel-swap |
| **EST** | Calendario / festival | Inti Raymi, Corpus, Semana Santa |

**Importante:** un tour puede ser P0 de **familia** y la URL concreta ser `variante` P2 (ej. Challenge 15D). La prioridad de la **fila** es de esa URL; la familia Desafío sigue siendo P0 empresa.

---

## 6. Explicación de cada línea (A–H)

| Cód. | Línea | Qué incluye | Cómo pensarla |
|------|-------|-------------|---------------|
| **A** | Circuitos Perú multi-destino | Empiezan en Lima o cruzan varias regiones (7–16D) | “Vacaciones Perú completo” — plata grande agentes |
| **B** | Circuitos Cusco & Machu Picchu | Foco Cusco/MP, pocos días o sin Lima | “Vine por Machu Picchu” — Desafío, Clásico, cortos, FD |
| **C** | Treks | Multi-día caminando (permisos, campamento, SKY…) | Producto operativo distinto; no mezclar con circuito hotel |
| **D** | Day tours Cusco | 1 día desde Cusco | Motor OTAs + add-ons a paquetes |
| **E** | Costa y otros | Ballestas, norte Moche… | Fuera del hub Cusco |
| **F** | Lujo | Misma lógica de viaje, hotel/marca premium | Atributo hotel, no 6 familias |
| **G** | Estacionales y especiales | Fiestas, romance, boda | Se encienden por fecha |
| **H** | Extensiones | Amazon, Huaraz, combos trail+selva | Se pegan a un circuito o se venden solos |

---

## 7. Explicación de cada familia (para hablar en la mesa)

### Línea A
- **LIMA_TIERRA_SAGRADA** — Clásico Lima + Cusco/MP sin oasis.  
- **LIMA_HUACACHINA_TIERRA_SAGRADA** — Lo mismo + Huacachina/Ballestas. Hermana, no la misma fila BBDD.  
- **PERU_ESPECTACULAR** — Circuito largo “bandera” (Lima–Cusco–lago–Arequipa…).  
- **PERU_WONDER_LARGO / ORIGENES_ANDES** — Mismo tipo de viaje con otro nombre; consolidar mensaje.  
- **ENCUENTRO_INCAS** — Circuito con nombre propio; no es Desafío.  
- **GASTRONOMICO_PERU** — Ángulo comida/historia; secundario.

### Línea B
- **DESAFIO_MACHU_PICCHU** — #1 paquetes. Challenge 7/8D canónico; el resto variantes.  
- **MP_CLASICO** — 5D “clásico” hotel+MP; distinto del Desafío.  
- **MP_HUMANTAY** — Paquete 6–7D con laguna (donde está la plata Humantay).  
- **MP_COLORIDA** — Paquete con Rainbow.  
- **MP_CORTO** — 2–4D (Incredible/Express/Moderate → uno solo).  
- **CUSCO_ESPECTACULAR** — Semana en Cusco sin ser “Perú entero”.  
- **MP_FULL_DAY** — Solo el día en MP.  
- **SV_MP_CORTO** — Valle + MP en 2D (no es day tour SV solo).  
- **MP_EXPERIENCIA** — Picnic/llamas/inolvidable… demasiadas URLs; consolidar.

### Línea C
- **INCA_TRAIL_CLASICO / CORTO** — Permisos; 4D y 2D canónicos.  
- **SALKANTAY** — Sky camp; 5D oficial.  
- **LARES / INCA_JUNGLE** — Alternativas trek.  
- **CHOQUEQUIRAO** — Nicho; aparcar SEO hasta decisión tour vs blog.  
- **AUSANGATE_DAY** — Day hike (está en treks por tema, es 1 día).

### Línea D
- **CITY_TOUR_CUSCO / VALLE_SAGRADO_FD** — Tops OTA; 1 URL cada uno.  
- **MARAS_MORAY** — Salineras; FD canónico, ATV/bici = modo.  
- **HUMANTAY_FD** — Entrada day; enlaza a MP_HUMANTAY.  
- **RAINBOW_FD** — Colorida; Palccoyo hermano; ATV modo.  
- **SOUTH_VALLEY / QESWACHAKA / PLANETARIUM** — Aparcar SEO.  
- **AVENTURA_DIA** — Condor, rafting, etc.; soporte.

### Líneas E–H
- **BALLESTAS_HUACACHINA_FD / MOCHE_NORTE** — Costa / norte.  
- **LUJO_*** — Un SKU por arquetipo; hotel en cotización.  
- **INTI_RAYMI / CORPUS / SEMANA_SANTA / BODA / ROMANCE** — Calendario o especial.  
- **AMAZONIA / AMAZON_CIRCUITO / HUARAZ_TESOROS / SHORT_INCA_AMAZON** — Extensiones y combos.

---

## 8. Frase para Clever / Elizabeth

> “La hoja mezcla inglés en `title`/`slug` porque el inventario SEO era del sitio EN. Las **familias** son las mismas en español y portugués: Desafío = Challenge = Desafio. Prioridad P0 es lo que más mueve paquetes u OTAs. El `rol` dice si esa URL es la oficial o una hermana que no debe pelearle en Google.”

---

*Documento hermano de `TAXONOMIA-FAMILIAS-PGT.md` · mapeo `datos/TAXONOMIA-FAMILIAS-PGT-MAPEO-73.csv`.*

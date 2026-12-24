# Guía de mesa — Clever + Elizabeth (+ Einel + 4 SEOs)

**Fecha:** 8 sep 2026  
**Para:** Jairo (hablar claro; jefes no son técnicos)  
**Scorecard 1 página (proyectar):** `SCORECARD-MESA-JAIRO-8SEP.html` (+ `.md`)  
**Guión hablado (Clever + Einel, ronda 4 SEOs):** `GUION-REUNION-CLEVER-4SEOS-8SEP.md`  
**Companion técnico:** `INFORME-DECISION-KEEP-CUT-8SEP-LIZET-ELIZABETH.md`  
**Datos crudos:** `TOURS-73-OWNER-FAMILY-8SEP.csv` · BBDD Lizet · extracto agente

---

## 1. Quién es quién en la sala (contexto político)

| Persona | Rol real | Qué le importa en esta reunión |
|---------|----------|--------------------------------|
| **Clever** | Dueño | Plata, leads, que el catálogo no sea un caos, que Drupal avance |
| **Elizabeth** | Coordinadora general (esposa de Clever) | Que ventas y operaciones puedan cotizar; que no “maten” productos que sí venden |
| **Einel** | Técnico / CMS (Drupal) | Que no le pidan mil URLs iguales; HTML limpio; menos deuda |
| **Lizet** | Jefa marketing + SEO + Ads | Ads y mensaje comercial; ella armó la **BBDD de paquetes** |
| **Areli** | SEO (½) | Su bloque 1 (tours con más clics históricos GSC) |
| **Ricardo** | SEO / webmaster | Su bloque 4 + accesos; no es dueño de la decisión comercial |
| **Jairo** | SEO bloque 3 | Dueño SEO del cutover de **sus** 18; propone criterio empresa |

**Regla de oro al hablar:** no digas “canibalización de keywords” sin traducir. Di: *“Google no sabe a cuál de nuestras 3 páginas iguales mandar al cliente, y nosotros tampoco sabemos a quién mejorar.”*

---

## 2. Glosario (léelo antes; úsalo en voz alta)

| Término | Qué significa en español de negocio |
|---------|-------------------------------------|
| **Tour / ficha / URL** | Una página del sitio (`/tour/...`) que describe un producto. |
| **SKU** | El “producto estándar” en catálogo (ej. Challenge 8 días). Ventas luego lo personaliza. |
| **Familia de producto** | Grupo de tours casi iguales (mismo viaje con distinto hotel, días o nombre). Ej.: todos los “Desafío/Challenge”. |
| **Custom / a medida** | Venta donde el agente escribe el programa a mano (7, 9, 10 días, +Maras, sin hotel…). **No** es una página web nueva. |
| **BBDD de paquetes (Lizet)** | Google Sheet / Excel de Lizet: cuenta **cuántos paquetes** se vendieron 2024–2026 por nombre de programa. Unidad = **paquetes**, no dólares. |
| **Extracto agente (carpeta `tour-sales-migration`)** | Archivos que **armó el asistente de Jairo** cruzando bookings 2024 de agentes, OTAS, GA4. **No** es el Sheet de Lizet. |
| **Matrix / decisión por familia** | Tabla de recomendación KEEP/CONSOLIDATE armada en ese extracto (inspirada en data de ventas/Elizabeth). |
| **KEEP** | Seguir invirtiendo tiempo SEO + Drupal en esa URL. |
| **CONSOLIDAR** | Dejar de empujar 2–3 URLs hermanas; elegir **una** canónica y el resto redirige o queda secundaria. |
| **APARCAR** | El producto puede existir en cotizador/Drive, pero **no** gastar SEO ahora (casi no vende / no hay demanda web). |
| **Canibalización** | Varias páginas pelean por el **mismo cliente** (mismo viaje). Google reparte visitas mal; el equipo duplica trabajo. |
| **Asignación por cuartiles de clics** | Cómo se repartieron los 73 tours el 25 ago: ordenados por clics de Google (16 meses) y partidos en 4 grupos iguales. |
| **GA4 sesiones** | Cuánta gente **mira** la página. No es venta. |
| **GSC clics** | Cuánta gente llega desde Google. En muchas fichas tour está casi en cero; el tráfico está en home/blogs. |
| **OTA** | Viator y similares: canal day-tour distinto al de agentes. |
| **Canónica** | La URL “oficial” de una familia (la que queremos que gane en Google y en la mesa de ventas). |

---

## 3. Dos fuentes que no debes mezclar (corrige el malentendido)

| Fuente | Quién la hizo | Qué mide | Para qué sirve en la mesa |
|--------|---------------|----------|---------------------------|
| **A. BBDD de paquetes 2024–2026** | **Lizet** (Sheet) | `# paquetes` por programa | Volumen real de lo que ventas registra |
| **B. Carpeta `tour-sales-migration-2026-09-07/`** | **Agente / Jairo** (no Lizet) | Bookings agentes 2024 en USD, OTAS, GA4 | Plata 2024 + contexto OTA/web |

Frase segura:

> “Lizet tiene la base de **paquetes**. Yo crucé además un extracto de **bookings en dólares 2024** y tráfico web. Las dos fuentes coinciden en lo grande: **Desafío/Challenge es el #1**. Donde diferían (tours cortos MP), priorizo la BBDD de Lizet porque cubre 2024–2026.”

---

## 4. Respuesta corta: ¿la asignación de tours estuvo bien?

### Qué se hizo (hecho verificable)

Los **73 tours** del Sheet se ordenaron por **clics históricos de Google** y se partieron en 4:

| Bloque | SEO | Posiciones | Lógica del reparto |
|--------|-----|------------|-------------------|
| 1 | Areli | #1–18 | Los que históricamente tenían **más clics** |
| 2 | Lizet | #19–36 | Siguiente franja |
| 3 | **Jairo** | #37–54 | Franja media-baja de clics |
| 4 | Ricardo | #55–73 | Casi todos con **0 clics** en ese ranking |

Eso fue **justo en carga** (≈18 cada uno) y **útil para migrar Drupal en paralelo**.

### Qué problema crea (negocio + SEO)

El reparto **no agrupó familias**. Resultado: el mismo producto está partido entre 2–3 personas.

Ejemplos que Clever/Elizabeth entienden sin jerga:

1. **Desafío / Challenge** (≈ **626 paquetes** en BBDD Lizet = ~1 de cada 4 paquetes del archivo)  
   - Lizet tiene el de **15 días**  
   - Jairo tiene el **8 días** (el que más se parece al best seller)  
   - Ricardo tiene el **Extreme** y otro “challenge”  
   → Tres SEOs mejorando el mismo viaje con nombres distintos = trabajo duplicado y mensaje confuso.

2. **Humantay**  
   - Lizet: paquete **Machu Picchu + Humantay 6D** (donde está la plata)  
   - Jairo: **Humantay full day** (entrada day-tour)  
   → No es error tener ambos, pero **deben coordinarse** (el FD debe empujar al 6D).

3. **Maras / Moray**  
   - Lizet: ATV · Jairo: full day · Ricardo: en bici  
   → Tres páginas del mismo atractivo.

4. **Circuitos Lima + Tierra Sagrada** (≈ **338 paquetes**, #2 en BBDD)  
   - Areli: 9D · Lizet: 7D  
   → Misma familia partida.

5. **Lujo / Deluxe** (casi no vende en BBDD ≈ 13 paquetes; **6 URLs** web)  
   - Areli 3 · Lizet 1 · Jairo 2 (Casa Andina + Inkaterra)  
   → Catálogo inflado partido en tres dueños SEO.

### Veredicto para la mesa

| Pregunta | Respuesta recomendada |
|----------|----------------------|
| ¿Estuvo mal repartir? | **No para migrar.** Sí para **optimizar producto/SEO a largo plazo.** |
| ¿Hay que reasignar ya todos los tours? | **No mañana.** Primero reglas de familia + canónicas. Reasignar solo los **conflictos P0**. |
| ¿Qué cambiaría si reasignamos por familia? | Menos pelea interna, 1 dueño por best seller, decisiones KEEP/CUT más rápidas, menos URLs hermanas. |
| ¿Tu lote “está mal”? | Tu lote **incluye el #1 de ventas (Challenge)** pese a tener pocos clics históricos. El ranking GSC **no** mide plata. |

---

## 5. Qué decisiones pedir (lista cerrada)

Di exactamente estas 5 (puedes marcarlas en papel):

1. **Una canónica Challenge 7/8D** (la de Jairo como base SEO). Variantes 9–15D y Extreme = cotización / páginas secundarias, no P0 SEO paralelo. Lizet y Ricardo **no compiten** con otra “versión Challenge” en Google.
2. **Humantay:** Lizet dueña del **6D** (plata); Jairo del **FD** como entrada que enlaza al 6D.
3. **Familia corta MP (2–4D):** de Incredible / Express / Moderate → **máximo 1 URL SEO** (dato BBDD: Moderate lideró 2025). Las otras consolidan.
4. **Deluxe:** a nivel empresa, **1** Grand Deluxe canónico (o hub lujo), no 6 fichas. Aparcar Casa Andina + Inkaterra en SEO.
5. **Regla de catálogo:** *customs = cotizador, no nueva URL.* Cada familia = 1 dueño SEO.

Opcional (si hay tiempo): reasignar formalmente familias multi-SEO (tabla §7) **después** del cutover Drupal, no frenar migración.

---

## 6. Argumentos y datos para jefes (copiar/pegar mental)

### A. “Vendemos custom encima de pocas familias”

- En BBDD Lizet: **589 nombres** distintos de programa vs **2 447 paquetes**.  
- **Qué implica:** el cliente compra “un Desafío”, no “la página web #47”.  
- **Qué proponer:** menos páginas, más calidad en las familias que sí mueven volumen.

### B. “El #1 no es el que tenía más clics en Google”

- Challenge ≈ **626 paquetes** (BBDD) y ~**26.5%** del revenue agentes 2024 en el extracto USD.  
- En el ranking GSC del 25 ago, Challenge 8D estaba en el **bloque 3** (pocos clics).  
- **Qué implica:** si solo migráramos “lo que rankea”, descuidaríamos lo que **vende**.

### C. “Tres páginas del mismo viaje nos restan, no suman”

- Challenge partido 3 SEOs; Maras ×3; Deluxe ×6; Wonder/Espectacular ×6.  
- **Qué implica:** Einel importa 6 veces lo mismo; ads y SEO se pisan; Clever ve catálogo gigante con poca claridad.

### D. “Ceros confirmados: no invertir SEO ahora”

En BBDD 2024–2026 ≈ **0 paquetes** (match): Q’eswachaka, Planetarium, Choquequirao trek, Corpus, Inkaterra.  
- **Qué implica:** pueden vivir en Drive/cotizador; **no** son prioridad de migración SEO.

### E. “Tráfico y ventas son dos relojes”

- Einel/tráfico: mirar GA4/GSC.  
- Elizabeth/Lizet: mirar paquetes/USD.  
- **Qué proponer:** KPI de migración = **familias KEEP vivas en Drupal + leads**, no “73 URLs verdes”.

---

## 7. Reasignación sugerida (solo conflictos; no barajar 73 de golpe)

| Familia | Situación hoy | Propuesta | Por qué |
|---------|---------------|-----------|---------|
| Challenge / Desafío | Lizet 15D · **Jairo 8D** · Ricardo Extreme | **Dueño SEO: Jairo** (8D canónica). Otras = soporte/cotización | 626 paq; evitar 3 dueños |
| Humantay | Lizet 6D · Jairo FD | **Lizet = paquete; Jairo = FD** con CTA al 6D | Plata en combo |
| Maras | Lizet ATV · Jairo FD · Ricardo bici | **1 canónica FD (Jairo)**; ATV/bici = variantes o aparcar SEO | Mismo atractivo |
| Short Inca | Areli 2D (+combo Amazon) · Jairo SV+3D | Areli dueña **Short 2D**; Jairo diferencia 3D o consolida hacia 2D si Ops elige 1 | Misma trail |
| Lima + Tierra Sagrada | Areli 9D · Lizet 7D | **Un dueño** (Areli tiene el top clics; o Lizet si Ads lo usa) · 1 canónica | #2 BBDD (~338 paq) |
| Rainbow | Areli FD+ATV · Lizet Palccoyo | Un dueño day-hike Rainbow; Palccoyo = hermano o consolidar | Misma intención “montaña colores” |
| Circuitos largos Wonder/Espectacular | Lizet + Jairo + Ricardo | **1 SKU largo empresa** (Espectacular 10D suele ser KEEP matrix); Wonder 13D no P0 | Evitar 6 largos |
| Deluxe | Areli/Lizet/Jairo | **1 hub/SKU lujo**; aparcar Casa/Inkaterra SEO | ~13 paq / 6 URLs |
| Sacred Valley FD | Ricardo ×3 | Ricardo consolida a **1** SV FD (también top OTA) | Canal day-tour |
| MP Classic 5D | Ricardo (0 clics sheet) pero **~135 paq BBDD** | Ricardo KEEP fuerte — **no aparcar** por GSC viejo | GSC ≠ ventas |

**Qué NO proponer hoy:** quitarle a Areli sus tops solo “porque venden menos en BBDD”. Su bloque trae clics/marca; el arreglo es **familia canónica**, no castigar personas.

---

## 8. Tu bloque (18) — qué dirás uno por uno (versión mesa)

Habla en este orden (best sellers primero):

### Mantener con foco (P0)

1. **Challenge 8D** — “Es el producto que más paquetes mueve en la base de Lizet (~626). Pedimos **una** página fuerte 7/8 días; lo custom lo cotiza ventas.”  
2. **Salkantay 5D** — “Marca trek; es de lo más visto en la web de mi lote. El 4D queda como hermano, no como prioridad igual.”  
3. **Humantay FD** — “El dinero está en paquetes 6–7D (bloque Lizet). Mi full day es la puerta de entrada; debe mandar al paquete.”  
4. **Maras FD** — “Day tour que sí aparece en OTAS; unificar con ATV/bici para no triplicar.”  
5. **Sacred Valley + Short Inca 3D** — “Familia Inca Trail regulada; coordinar con el Short 2D de Areli para no pelearnos.”

### Soporte / cupo

6. **Salkantay 4D** — vivo, SEO liviano.  
7. **Spectacular Cusco 7D** — bajo volumen; opcional.

### Consolidar (no tres prioridades)

8–10. **Incredible / Express / Moderate** — “Tres versiones del Machu Picchu corto. En 2025 la BBDD muestra más volumen en **Moderate**. Elegimos **una**; las otras no compiten en Google.”  
11. **Wonder 13D** — “Un solo circuito largo a nivel empresa (con Espectacular de Lizet); el mío no es P0.”

### Aparcar SEO (siguen existiendo si ventas quiere)

12–18. Q’eswachaka · Planetarium · Corpus · Deluxe Casa · Deluxe Inkaterra · South Valley · Choquequirao  
— “En la BBDD 2024–2026 no aparecen (o casi). No vamos a gastar la migración ahí.”

---

## 9. Guion 90 segundos (apertura tuya)

> “El reparto de agosto fue justo: ~18 tours cada uno, ordenados por clics de Google. Eso sirve para migrar en paralelo.  
> Lo que **no** hace es agrupar el mismo producto: Challenge está en tres SEOs, Maras en tres, Deluxe en seis.  
> Con la **BBDD de paquetes de Lizet**, Challenge es ~1 de cada 4 paquetes. Propongo reglas de familia: **una URL canónica por best seller**, customs en cotizador, y aparcar lo que tiene cero en la base.  
> No pido rehacer los 73 mañana; pido **cinco decisiones** de canónicas para no canibalizarnos entre nosotros y para que Drupal no multiplique basura.”

Luego: leer las 5 decisiones del §5.

---

## 10. Qué datos proyectar / compartir (pantalla)

1. Tabla simple: **Familia → paquetes BBDD → cuántas URLs web → cuántos SEOs**.  
2. Slide Challenge: 626 paq + “36 nombres distintos en ventas” (custom).  
3. Slide “GSC ≠ plata”: Classic 5D (Ricardo) con pocos clics sheet pero ~135 paq.  
4. Lista KEEP / CONSOLIDAR / APARCAR de tu lote (sin jerga).  
5. CSV/Excel solo si preguntan el detalle (`TOURS-73-OWNER-FAMILY-8SEP.csv`).

**No proyectar:** Sheet 25 ago como ranking de verdad (impresiones infladas vs API).

---

## 11. Si te empujan

| Empuje | Respuesta |
|--------|-----------|
| “Hay que migrar los 73 igual” | “Migrar ≠ priorizar SEO. Einel puede tener nodos; el foco de calidad es KEEP.” |
| “No toquen mi tour X” | “No borramos el producto; dejamos de pelear SEO entre hermanos.” |
| “Reasignemos todo ya” | “Primero canónicas; reasignación formal en una segunda reunión con los 4.” |
| “¿Por qué tú tienes el Challenge?” | “Por el cuartil GSC. La data de ventas dice que debe ser P0 empresa; por eso pido dueño único, no pelea.” |

---

*Afirmar solo BBDD Lizet + extracto documentado + listado 73 del Sheet. Matching de nombres BBDD↔slug es heurístico (~25% paquetes sin familia mapeada).*

# Informe de decisión — KEEP / APARCAR / CONSOLIDAR + asignación 4 SEOs

**Fecha:** 8 sep 2026 (corregido: fuentes + lenguaje claro)  
**Alcance:** 18 tours de Jairo (bloque 3) · contexto de los **73 tours / 4 SEOs**  
**Audiencia:** Clever, Elizabeth, Einel, cuarteto SEO  
**Guía para hablar en la mesa:** `GUIA-MESA-CLEVER-ELIZABETH-8SEP.md`

---

## 0. Fuentes — quién creó qué (leer primero)

Antes este informe mezclaba “Lizet” con archivos que **no** hizo Lizet. Aquí la corrección:


| #     | Fuente                                                                                                                                                                                                            | Quién la creó                                              | Qué es                                                      | Unidad                     | Límite                                                                                                      |
| ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------------- | -------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **1** | **BBDD de paquetes 2024–2026** ([Sheet](https://docs.google.com/spreadsheets/d/1i8WhEYyEO97cEUgN-Z8kaWraPV_GHxUrx9VF-wHbahU/edit) · xlsx en Downloads · copia `04-producto/datos/bbdd-paquetes-lizet-2024-2026/`) | **Lizet**                                                  | Registro de programas vendidos                              | `# paquetes` (no USD)      | Nombres libres; match a URL web es aproximado                                                               |
| **2** | Carpeta `04-producto/datos/tour-sales-migration-2026-09-07/` (+ Excel `PGT-tour-sales-migration-…xlsx`)                                                                                                           | **Asistente/agente de Jairo**                              | Cruce de bookings agentes 2024, OTAS, GA4, biblia Drive     | USD / filas OTA / sesiones | Solo agentes del extracto 2024; no es toda la empresa                                                       |
| **3** | `01-decision-matrix-families.csv` (dentro de esa carpeta)                                                                                                                                                         | **Agente** resumiendo criterio comercial sobre el extracto | KEEP/CONSOLIDATE por **familia**                            | —                          | No es un “OK firmado” de Lizet; es propuesta alineable a ventas                                             |
| **4** | Sheet `PGT_URLs_keywords_canibalizacion_2` (25 ago)                                                                                                                                                               | Equipo SEO / Ricardo                                       | 73 tours ordenados por clics GSC 16 meses → **bloques 1–4** | Clics/impr GSC             | Útil para reparto de carga; **no** para ranking de plata; impr del sheet viejo no usar como verdad absoluta |
| **5** | GA4 / GSC export SA (7 sep)                                                                                                                                                                                       | Service account PGT                                        | Tráfico reciente                                            | Sesiones / clics           | Tráfico ≠ venta                                                                                             |


**Frase correcta:**  
“Lizet aportó la **BBDD de paquetes**. El folder `tour-sales-migration` lo armé yo (con el agente) para cruzar plata 2024 + OTAS + web. Las conclusiones grandes coinciden; donde 2025 cambia el corto MP, manda la BBDD.”

---



## 1. Glosario corto


| Dice el informe    | Significa                                                                       |
| ------------------ | ------------------------------------------------------------------------------- |
| **KEEP_CORE**      | Esta URL merece tiempo SEO + Drupal ahora                                       |
| **KEEP_SUPPORT**   | Existe, pero con menos esfuerzo (hermano de un CORE)                            |
| **CONSOLIDAR**     | Varias URLs casi iguales → elegir **una**; las otras no se empujan              |
| **APARCAR**        | No invertir SEO ahora (0 o casi 0 señal). El producto puede seguir en cotizador |
| **Familia**        | Mismo viaje con distinto nombre/días/hotel                                      |
| **Canónica**       | La URL “oficial” de esa familia                                                 |
| **Canibalización** | Varias páginas pelean el mismo cliente / mismo Google                           |
| **Custom**         | Venta a medida escrita por el agente; no es una ficha web nueva                 |


---



## 2. Cómo se asignaron los 73 tours (y si conviene reasignar)



### 2.1 Hecho: reparto por cuartiles de clics GSC

Orden del Sheet (más clics → menos):


| Bloque | SEO       | Ranks | Criterio             |
| ------ | --------- | ----- | -------------------- |
| 1      | Areli     | 1–18  | Más clics históricos |
| 2      | Lizet     | 19–36 | Siguiente            |
| 3      | **Jairo** | 37–54 | Media-baja           |
| 4      | Ricardo   | 55–73 | Casi 0 clics         |


Lista completa con familia: `TOURS-73-OWNER-FAMILY-8SEP.csv`.

### 2.2 ¿Fue adecuada?


| Criterio                                        | ¿OK?                  | Explicación                                                   |
| ----------------------------------------------- | --------------------- | ------------------------------------------------------------- |
| Carga igual (~18 c/u)                           | Sí                    | Sirve para migrar Drupal en paralelo                          |
| Justicia por “quién tenía tráfico GSC”          | Sí, según esa métrica | Areli recibió los tops de clics del sheet                     |
| Alineación con **ventas** (BBDD)                | **No del todo**       | El best seller Challenge cayó en bloque 3 (pocos clics sheet) |
| Evitar que el mismo producto tenga 3 dueños SEO | **No**                | Familias partidas entre SEOs (ver §2.3)                       |


**Conclusión:** la asignación está **bien para repartir trabajo de migración**. Está **mal como mapa permanente de ownership de producto**. No hace falta barajar los 73 mañana; sí hace falta **dueño por familia** en los conflictos P0.

### 2.3 Canibalización entre SEOs (lo que cambiaría al analizar “los demás”)

Estos son los choques que importan en la mesa:

#### A) Challenge / Desafío — ~626 paquetes BBDD (~26% del archivo)


| SEO       | URL                                                          |
| --------- | ------------------------------------------------------------ |
| Lizet     | `challenge-of-the-incas-15d`                                 |
| **Jairo** | `machu-picchu-challenge-8d`                                  |
| Ricardo   | `machu-picchu-extreme-challenge` (+ otro “challenge” andino) |


**Qué significa:** tres personas pueden “mejorar SEO” del mismo viaje estrella. Google y el cliente ven varias puertas.  
**Qué proponer:** **1 canónica 7/8D (Jairo)**; el resto cotización / secundario.  
**Si no se cambia:** duplican esfuerzo; el mensaje de marca se diluye.

#### B) Humantay — ~105 paquetes (casi todo combo)


| SEO   | URL                                                     |
| ----- | ------------------------------------------------------- |
| Lizet | `machu-picchu-humantay-lake-6d` ← donde está el volumen |
| Jairo | `humantay-lake-full-day` ← day tour entrada             |


**Qué significa:** no son el mismo SKU; son **escalera** (FD → paquete).  
**Qué proponer:** coordinar CTAs; no pelear keyword como si fueran rivales.

#### C) Maras / Moray — 3 modos, 3 SEOs

Lizet ATV · Jairo FD · Ricardo bici.  
**Proponer:** 1 canónica FD; variantes sin SEO P0 paralelo.

#### D) Lima + Tierra Sagrada — ~338 paquetes (#2 BBDD)

Areli 9D · Lizet 7D.  
**Proponer:** 1 dueño + 1 canónica (o 7D/9D como opciones en la misma familia, no dos estrategias SEO).

#### E) Deluxe — ~13 paquetes BBDD · **6 URLs** · 3 SEOs

Areli 3 · Lizet 1 · Jairo 2 (Casa Andina + Inkaterra).  
**Proponer:** aparcar SEO de las de Jairo; 1 hub/SKU lujo empresa.

#### F) Circuitos largos (Espectacular / Wonder / Origins…)

Lizet + Jairo + Ricardo = hasta **6 URLs**.  
**Proponer:** 1 SKU largo KEEP; Wonder 13D no es P0.

#### G) Dato que cambia la lectura de Ricardo

`classic-machu-picchu-5d` está en bloque 4 (0 clics en el ranking sheet) pero la BBDD atribuye **~135 paquetes** a familia Classic 5D.  
**Qué significa:** “0 clics en el Excel viejo” ≠ “no vende”. No aparcar por GSC solo.

### 2.4 ¿Reasignar o no?


| Opción                                                       | Cuándo                 | Efecto                                                                 |
| ------------------------------------------------------------ | ---------------------- | ---------------------------------------------------------------------- |
| **A. Dejar bloques 1–4 como están**                          | Durante cutover Drupal | No frena migración; sigue el riesgo de trabajo cruzado                 |
| **B. Reglas de familia sin mover nodos** (recomendado ahora) | Esta reunión           | Canónicas + CTAs + consolidar; cada SEO sabe qué no empujar            |
| **C. Reasignar ownership P0**                                | Segunda reunión        | Challenge→dueño único; Humantay split FD/6D explícito; Deluxe→un dueño |


**Recomendación:** **B ahora**, **C en 1–2 semanas**. Reasignar los 73 de golpe no aporta si no hay canónicas.

---



## 3. Argumentos generales (explicados)



### A. El catálogo web no es como vende el equipo

**Dato:** muchos nombres distintos en BBDD (centenares) para pocas familias reales.  
**Qué significa:** el agente arma el viaje en el chat/Excel; no abre 10 URLs.  
**Implicación:** SEO debe reforzar **familias**, no cada variante custom.

### B. Reducir tours casi iguales

**Ejemplo:** Incredible 2D + Express 3D + Moderate 4D = mismo “MP corto”.  
**Qué significa:** tres puertas al mismo tipo de viaje.  
**Implicación:** máx. 1 con foco SEO (BBDD 2025 favorece Moderate).

### C. Day tours OTA ≠ agentes

City Tour / Sacred Valley dominan OTAS (bloques de otros). En tu lote, Maras sí aparece. Humantay FD / Q’eswachaka casi no en OTA del extracto.

### D. Temporada

Alta seca mayo–octubre (treks, Challenge, day hikes). Corpus/Inti = calendario; no P0 todo el año.

### E. Dos KPIs

Elizabeth/Lizet → paquetes/plata. Einel → tráfico mientras el sitio duele.  
Este informe prioriza **familias que venden + menos URLs duplicadas**; GA4/GSC apoyan, no mandan solos.

### F. Humantay: no confundir FD con paquete

Filas “MP + Laguna Humantay 6–7d” **no** son `humantay-lake-full-day`. El FD se mantiene como entrada, no porque la planilla diga “full day”.

---



## 4. Matriz de decisión (lote Jairo)


| Decisión         | Criterio en palabras simples                       |
| ---------------- | -------------------------------------------------- |
| **KEEP_CORE**    | Vende (familia) o es marca clara; 1 URL oficial    |
| **KEEP_SUPPORT** | Útil como hermano/comparación; poco esfuerzo       |
| **CONSOLIDAR**   | Dejar de empujar esta URL; mandar al canónico      |
| **APARCAR**      | Casi nula señal 2024–2026; no gastar migración SEO |


---



## 5. Tour por tour (lote Jairo) — qué significa cada decisión

En cada tour: **Decisión** · **Datos** · **Qué significa** · **Qué decir en la mesa** · **Acción**.

---



### KEEP_CORE



#### 1) Machu Picchu Challenge 8D — `machu-picchu-challenge-8d`

**Decisión: KEEP_CORE** (canónica 7/8D)

- **Datos:** BBDD Lizet ≈ **627 paquetes** familia Desafío (2024–2026). Extracto agentes 2024 ≈ **US$ 152k · 26.5%** revenue de ese extracto. GA4: de lo más visto de tu lote.
- **Qué significa:** es el producto estrella de la empresa en estos datos. Mantener y pulir **una** página. No crear páginas por cada duración custom.
- **Qué decir:** “Uno de cada cuatro paquetes de la base de Lizet toca Desafío. Pedimos una ficha 7/8 días; ventas sigue cotizando 9–12 días encima.”
- **Acción:** ficha impecable; enlaces desde hub MP; coordinar con Lizet/Ricardo para que 15D/Extreme no sean P0 SEO paralelo.



#### 2) Salkantay SKY 5D — `the-classic-salkantay-trek-5d`

**Decisión: KEEP_CORE**

- **Datos:** BBDD familia Salkantay ≈ **17 paquetes** (bajo vs Challenge). GA4: **#1 sesiones** de tu lote. Matrix/agente: KEEP por marca trek.
- **Qué significa:** no es el #1 de plata, pero es **marca de trek** que la gente mira en la web. Vale la pena la ficha.
- **Qué decir:** “Pocos paquetes con ese nombre exacto, pero es el trek que más miran en mi lote; lo dejamos fuerte. Areli tiene un 2D Humantay+Salkantay: coordinamos para no pelear el mismo trek.”
- **Acción:** H1 Sky Camp 5D; tabla vs 4D; packing/altitud.



#### 3) Humantay Lake Full Day — `humantay-lake-full-day`

**Decisión: KEEP_CORE (con salvedad)**

- **Datos:** BBDD tema Humantay ≈ **109 paquetes**, casi todos **combos 6–7D** (URL de Lizet). Tu FD: pocas/cero filas literales “full day”.
- **Qué significa:** el dinero no está en tu URL exacta; está en el paquete. Tu página es la **puerta** day-tour.
- **Qué decir:** “El full day no compite con el 6D: lo alimenta. Si hay que cortar URLs, el 6D de Lizet pesa más en plata.”
- **Acción:** CTA “también en paquetes 6D”; no canibalizar el 6D.



#### 4) Maras / Moray / Salineras FD — `maras-moray-and-the-salineras-full-day`

**Decisión: KEEP_CORE (day tour)**

- **Datos:** BBDD ≈ **13 paquetes** tema Maras. OTAS del extracto lo menciona. Lizet tiene ATV; Ricardo bici.
- **Qué significa:** producto day-tour real; el problema es **triplicar** modos.
- **Qué decir:** “Dejamos el full day como canónico; ATV y bici no necesitan la misma prioridad SEO.”
- **Acción:** 1 canónica; variantes secundarias.



#### 5) Sacred Valley + Short Inca 3D — `sacred-valley-short-inca-trail-3d`

**Decisión: KEEP_CORE (familia trail)**

- **Datos:** Familia Inca Trail / Short tiene volumen en BBDD y en matrix (KEEP regulado). Areli tiene **Short 2D** (más “puro”).
- **Qué significa:** tu 3D es combo SV+Short; puede pisarse con el 2D de Areli.
- **Qué decir:** “Inca Trail regulado se queda. Coordinamos copy con el Short 2D de Areli para no pelear la misma búsqueda.”
- **Acción:** diferenciar 3D vs 2D o consolidar si Ops elige un solo Short.

---



### KEEP_SUPPORT



#### 6) Salkantay SKY 4D — `salkantay-trek-4-days`

**Decisión: KEEP_SUPPORT**

- **Datos:** BBDD ≈ **3 paquetes**; GA4 bajo vs 5D.
- **Qué significa:** útil para comparar “4 o 5 días”; no merece el mismo esfuerzo que el 5D.
- **Qué decir:** “Hermano del 5D; vivo pero liviano.”



#### 7) Spectacular Cusco 7D — `spectacular-cusco-7-days`

**Decisión: KEEP_SUPPORT / cupo opcional**

- **Datos:** BBDD ≈ **23 paquetes**; extracto USD bajo.
- **Qué significa:** existe y se cotiza; no es estrella.
- **Qué decir:** “Si hay que soltar uno más de SEO, este es candidato; ventas puede seguir usándolo.”

---



### CONSOLIDAR



#### 8) Incredible Machu Picchu 2D

- **Datos:** BBDD ≈ **37 paquetes**; extracto 2024 poco USD; matrix decía consolidar.
- **Qué significa:** hay demanda de “MP corto”, pero no justifica tres URLs.
- **Qué decir:** “Parte de la familia corta; no P0 frente a Challenge.”



#### 9) Machu Picchu Express 3D

- **Datos:** BBDD ≈ **9 paquetes** (el más débil de los tres cortos).
- **Qué significa:** mucho tooling en Drive, poca venta relativa.
- **Qué decir:** “Catálogo inflado clásico: existe en archivos, casi no mueve.”



#### 10) Machu Picchu Moderate 4D

- **Datos:** BBDD ≈ **45 paquetes**, de ellos **37 en 2025**.
- **Qué significa:** **cambia** la idea de “consolidar a ciegas”: si debe vivir **un** corto, Moderate es el mejor candidato por volumen reciente.
- **Qué decir:** “Si elegimos un solo Machu Picchu corto para SEO, los números de Lizet 2025 apuntan a Moderate, no a Express.”



#### 11) Wonder of Peru 13D

- **Datos:** BBDD Wonder/Maravilhoso ≈ **21 paquetes**; matrix: 1 SKU 12–13d. Lizet/Ricardo tienen otros largos (Espectacular 10D, etc.).
- **Qué significa:** hay plata en circuitos largos, pero **repartida en demasiadas URLs**.
- **Qué decir:** “Un solo largo a nivel empresa; el mío no pelea SEO con Espectacular.”

---



### APARCAR (foco SEO)



#### 12) Q’eswachaka Full Day

- **Datos:** BBDD **0** · OTAS extracto 0 · poco tráfico.
- **Qué significa:** producto cultural nicho sin motor de ingreso en estos años.
- **Qué decir:** “Puede quedar en cotizador; no es prioridad de migración SEO.”



#### 13) Cusco Planetarium

- **Datos:** ceros cruzados.
- **Qué decir:** “Candidato a no gastar Drupal/SEO.”



#### 14) Corpus Christi 4D

- **Datos:** 0 en BBDD match · solo junio.
- **Qué decir:** “Landing de temporada, no ficha todo el año.”



#### 15–16) Grand Deluxe Casa Andina / Inkaterra 5D

- **Datos:** BBDD casi 0 / 0 Inkaterra · 6 URLs lujo en total empresa.
- **Qué decir:** “Dos hoteles distintos, mismo viaje de 5 días: duplicado. Aparcar ambos en SEO; un lujo canónico a nivel empresa.”



#### 17) Tour South Valley

- **Datos:** ~1 paquete · Tipón lo come contenido blog.
- **Qué decir:** “Aparcar SEO tour.”



#### 18) Choquequirao Trek 5D

- **Datos:** BBDD **0** · GSC tema a menudo gana el **blog**, no el tour.
- **Qué decir:** “Aparcar SEO del trek salvo que Ops declare la ficha tour como canónica y el blog enlace a reservar.”

---



## 6. Resumen ejecutivo (1 pantalla)


| Tipo                     | En tu lote                                      | Evidencia en español                                |
| ------------------------ | ----------------------------------------------- | --------------------------------------------------- |
| #1 plata / paquetes      | **Challenge**                                   | ~627 paq BBDD Lizet; ~26% USD extracto agentes 2024 |
| Trek marca + miradas web | **Salkantay 5D**                                | Top GA4 lote; KEEP pese a pocos paq con ese nombre  |
| Tema que vende en combo  | **Humantay**                                    | Plata en 6–7D (Lizet); tu FD es entrada             |
| Day tour con sentido     | **Maras**                                       | OTA + tema real; unificar vs ATV/bici               |
| Cortos MP                | Incredible/Express/Moderate                     | Consolidar a **≤1** (Moderate si hay que elegir)    |
| Ceros                    | Q’eswa, Planetarium, Choque, Corpus, Inkaterra… | Aparcar SEO                                         |


**P0 Drupal/SEO (tu bloque):** Challenge 8D · Salkantay 5D · Humantay FD · Maras · SV+Short 3D  
**Liviano:** Salk 4D · Spectacular Cusco  
**Consolidar:** cortos MP + Wonder  
**Aparcar:** 12–18  

---



## 7. Pedidos transversales a Clever / Elizabeth / Einel

1. **Regla:** 1 URL SEO por familia; custom = cotizador.
2. **Challenge:** dueño SEO único (propuesta: Jairo 8D).
3. **Humantay:** Lizet 6D + Jairo FD enlazado.
4. **Deluxe / largos / Maras:** consolidar canónicas empresa.
5. **Éxito de migración:** familias KEEP vivas + leads/bookings familia — no “73/73 verdes”.

---



## 8. Guion 90 s

Ver texto completo en `GUIA-MESA-CLEVER-ELIZABETH-8SEP.md` §9.

Versión mínima:

> “El reparto por clics fue justo para migrar. No agrupa familias: Challenge está en tres SEOs. La BBDD de Lizet dice que Challenge es ~1 de cada 4 paquetes. Propongo canónicas por familia, consolidar cortos y aparcar ceros — sin frenar Drupal.”

---



## 9. Archivos de soporte


| Archivo                                              | Qué es                                                                     |
| ---------------------------------------------------- | -------------------------------------------------------------------------- |
| `GUIA-MESA-CLEVER-ELIZABETH-8SEP.md`                 | Cómo hablar con jefes + glosario + 5 decisiones                            |
| `TOURS-73-OWNER-FAMILY-8SEP.csv`                     | 73 tours · owner · familia                                                 |
| `ANALISIS-4-SEOS-ASIGNACION-8SEP.json`               | Cruce familias / BBDD                                                      |
| `04-producto/datos/bbdd-paquetes-lizet-2024-2026/`   | **BBDD Lizet** (xlsx + match Jairo)                                        |
| `04-producto/datos/tour-sales-migration-2026-09-07/` | **Extracto agente** (USD 2024, OTAS, matrix) — **no** es el Sheet de Lizet |
| `TABLA-MAESTRA-TOURS-JAIRO-2026-09-07.csv`           | Multi-fuente previa lote Jairo                                             |


---

*Matching BBDD↔slug es heurístico (~25% paquetes sin familia web mapeada). Afirmar solo lo tabulable en BBDD + extracto + Sheet 73.*
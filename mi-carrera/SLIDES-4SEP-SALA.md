# Guion con contexto — presentación 4 sep

**Proyectar:** abre `presentacion-4sep.html` en Chrome → F11.  
**Capturas:** carpeta `capturas-presentacion/` (11 ya tomadas; 5 opcionales tuyas — ver README ahí).  
**Duración sugerida:** 16–20 min + preguntas.

No hace falta memorizar todo. Lee la columna **Contexto** antes de la reunión; en sala usa **Qué decir**.

---

# Glosario rápido (léelo una vez)

| Palabra | Qué significa en esta reunión |
|---------|--------------------------------|
| **Bloque** | El lote de URLs que Ricardo repartió el 25 ago. Tú = tours bloque 3 + blogs bloque 4. |
| **Staging** | Sitio de prueba (la IP de Drupal). No es www. Los clientes no deberían llegar ahí. |
| **Slug** | El final de la URL: `the-classic-salkantay-trek-5d`. Si cambia en la migración, Google “pierde” la página vieja. |
| **Pathauto** | En Drupal: módulo que genera `/tour/slug` en vez de `/product/9`. |
| **PSI / PageSpeed** | Herramienta de Google que da nota 0–100 de velocidad en el lab (no es ranking). |
| **LCP** | “Largest Contentful Paint”: cuánto tarda en verse la imagen/texto grande. Ideal &lt;2,5 s. |
| **JSON-LD / schema** | Datos estructurados en la página (Product, FAQ…). Ayudan a rich results; no son magia sola. |
| **noindex** | Meta/robots que dice a Google “no me indexés”. next. lo tiene a propósito. |
| **CTR** | Clics ÷ impresiones. Posición buena + CTR bajo = el snippet (title/meta) no invita a entrar. |
| **Canibalización** | Dos URLs pelean la misma keyword (ej. `/blog/slug/` y `/blog/cusco/slug/`). |
| **301** | Redirect permanente. Le dice a Google: “esta URL vieja ahora es esta”. |
| **GSC** | Google Search Console. Impresiones/clics/posición de **www**, no de next. |
| **GA4** | Analytics. Sesiones y eventos (ej. `whatsapp_click`). |
| **HTML v7** | Tu plantilla de cuerpo de tour (tabs Overview / Itinerary / Included…) lista para Drupal. |

---

# Etapa A — Contexto (≈2 min)

## Portada A

**Para qué existe esta slide:** Separar la charla en bloques mentales. La gente se orienta mejor si ve “ahora empieza la parte X”.

**Qué decir:** “Voy por etapas: primero el reparto, después tours, blogs y al final los archivos.”

---

## A1 — Para qué estamos aquí

**Contexto:** La reunión no es “Jairo presenta next.js”. Es el cuarteto mostrando el trabajo de **migración SEO WP → Drupal**. La consigna típica es 1 tour + 1 blog; tú traes más porque tu bloque es grande y ya tienes evidencia.

**Qué decir:**  
“Me tocó el bloque 3 de tours y el 4 de blogs. Traje el piloto Salkantay, Humantay como segundo, tres blogs, la lista completa y los archivos del lote.”

**No digas:** que next. reemplaza Drupal mañana; que “ganaste” al resto.

---

## A2 — Tres sitios

**Contexto:** Si no aclaras esto, alguien pregunta “¿por qué next. no está en Search Console?” y te desvía. www = verdad de Google. Drupal IP = migración. next. = lab/CMS.

**Qué decir:**  
“Miro la misma ficha en tres lados. Los números de Google son de www. next. está en noindex.”

---

# Etapa B — Asignación (≈3 min)

## Portada B

**Contexto:** Aquí demuestras que no trajiste “una URL bonita”: trajiste el **lote**.

---

## B1 — Cuarteto

**Contexto:** El 25 ago Ricardo partió ~73 tours y ~454 blogs en 4. Tú tienes CSV exacto (18 + 115). Los otros ~18 y ~113 cada uno; **no tienes sus CSVs en el repo**, así que di “aprox. igual” y que la lista fina está en el Sheet del grupo.

| Persona | Tours | Blogs |
|---------|-------|-------|
| Areli | Bloque 1 | Bloque 3 |
| Lizet | Bloque 2 | Bloque 2 |
| **Jairo** | **3** | **4** |
| Ricardo | 4 | 1 |

**Qué decir:**  
“Así se repartió. Yo confirmé el mío en CSV: dieciocho tours, ciento quince blogs. El de los demás está en el Sheet; el tamaño es del mismo orden.”

---

## B2 — Lista de 18 tours

**Contexto:** No leas los 18. Señala la slide 2–3 segundos y nombra los que vas a abrir: Salkantay 5D y Humantay. Si preguntan “¿Belmond?”, no está en tu lote.

**Qué decir:**  
“Estos son los dieciocho. Abro Salkantay a fondo y Humantay como segundo.”

**Baseline (25 ago):** 19.734 impr, pos media 39,2, **ninguno en top 10**. Eso no es “fracaso tuyo”: es el punto de partida del lote.

---

## B3 — Blogs top

**Contexto:** Aquí se entiende el problema de CTR: Things MP ya está en pos ~6 y casi no hace clic. Por eso editaste el title en www.

**Qué decir:**  
“De los ciento quince, estos son los de más impresiones. Things MP, Museums y Circuit 3 son los que demuestro.”

---

## B4 — Los otros tres

**Contexto:** No tienes CSV de Areli/Lizet/Ricardo en el repo. Inventar sus URLs se ve mal. El Sheet compartido es la fuente. Tú solo confirmas el reparto y que cada uno muestra su bloque.

**Qué decir:**  
“Areli, Lizet y Ricardo tienen el mismo esquema de bloques. Su lista está en el Sheet. Yo exporté el mío a CSV.”

---

# Etapa C — Tours (≈5 min) · navegador + capturas

## Portada C

Luego usas **capturas en la slide** o cambias a pestaña live. Si el proyector va lento, quédate en las capturas del HTML.

---

## C1 — Salkantay WP

**Contexto:** Esta es la ficha “de dinero” del lote con **PSI en las tres plataformas**. GA4: poca gente llega directo al trek; llegan a `/packages/`. Por eso velocidad + hubs importan.

**Señalar en captura/live:** precio 731, WhatsApp, sensación de página pesada.

**Qué decir:**  
“WordPress hoy. PageSpeed 55, LCP 6,8 segundos. Trece sesiones en GA4 contra quinientas cuarenta en packages.”

---

## C2 — Salkantay Drupal

**Contexto:** Antes el staging usaba `/product/9`. Tú (con Einel) dejaste `/tour/slug`. Eso es SEO de migración: **misma URL que WP**. Schema 0 y LCP 18 s = trabajo pendiente de plataforma, no “no migraste”.

**Qué decir:**  
“Drupal: mismo slug que WP, tabs, fotos. El PageSpeed del 28 de agosto, medido aún como product 9, dio 13. En esta URL todavía no hay JSON-LD.”

---

## C3 — Salkantay next.

**Contexto:** Es el techo técnico. **noindex** → no digas “ya rankea”. `whatsapp_click` = 12 es el tag nuevo; el 91 es evento viejo de teléfono/chat — no lo mezcles.

**Qué decir:**  
“Misma ficha en next.: 100 de PageSpeed, LCP 1,4. Está en noindex. El evento limpio de WhatsApp van doce.”

---

## C4 — Humantay

**Contexto:** Evita la crítica “solo mostró uno”. Humantay está en tu CSV con muchas impr y en el maestro como seo_ok.

**Qué decir:**  
“Segundo ejemplo del mismo bloque: Humantay. En el maestro ya figuraba con alias y SEO OK.”

---

# Etapa D — Blogs (≈5 min)

## D1 — Things MP (3 capturas)

**Contexto:**  
- **28 ago:** editaste el WordPress del **blog** (`/blog/wp-admin/`, otro admin). Title a 44 chars.  
- **CTR:** aún no hay ventana limpia para decir “subió”. Sé honesto.  
- **Drupal:** Einel importó; el title ya es el tuyo; related sigue Lima (Parque del Amor). En sala: **describe el hecho**, no sermón “importar no es optimizar”.

**Qué decir:**  
“Things MP: seis mil impresiones, un clic. El 28 de agosto cambié title y meta en www. Drupal ya tiene ese title. En next. está la versión con FAQ y tours.”

---

## D2 — Circuit 3

**Contexto:** Query comercial (`circuit 3 machu picchu`). WP title vago; body históricamente sucio. next. tiene 3A–3D.

**Qué decir:**  
“Circuit 3: Google ya nos muestra cerca de página uno y casi nadie entra. En next. el title nombra 3A a 3D.”

---

## D3 — Museums

**Contexto:** Segundo P0 del análisis (pos 6,3). Muestra que no es solo un blog.

**Qué decir:**  
“Museums: dos mil quinientas impresiones. Misma idea de snippet corto.”

---

## D4 — Capturas opcionales (PSI / GSC / Rank Math)

**Contexto:** Solo si las tomaste (12–14). Si no, salta: la slide queda gris y no pasa nada.

**Qué decir:**  
“Aquí el PageSpeed de las tres capas, el GSC de Circuit 3 y el Rank Math del title que cambié.”

---

# Etapa E — Entregables (≈4 min)

Aquí **explicas** cada cosa como si el que escucha no hubiera abierto el repo.

## E1 — Migración tours

| Entregable | Explicación humana |
|------------|-------------------|
| `jairo-migracion-maestro.csv` | Excel/CSV con tus URLs, titles, metas y estado en Drupal. Es el tablero del lote. |
| HTML v7 / packs | El texto del tour ya cortado en pestañas. Einel/tú lo pegan en Drupal. |
| Clipboard titles | Lista para Ctrl+C / Ctrl+V en Metatag. Evita titles de 90 caracteres. |
| `optimize-tour-images.mjs` | Programa que baja peso y pone ALT. Drupal a menudo **no acepta WebP**, por eso saca JPEG. |

**Qué decir:**  
“Para los dieciocho tours dejé el CSV maestro, el HTML en tabs, el clipboard de titles y el script de fotos.”

---

## E2 — Blogs / 301

| Entregable | Explicación humana |
|------------|-------------------|
| `redirects-blog-301.csv` | 454 filas. Ejemplo: si Google tiene indexada `/blog/cusco/things-to-do…`, el 301 manda a `/blog/things-to-do…`. Sin esto, al migrar se duplican señales. |
| Fix Things MP en www | Trabajo en producción. Spec que Drupal ya pegó (title). |
| 3 blogs next. | Modelo: title corto, FAQ, related a tours. |

**Qué decir:**  
“En blogs, el CSV de 301 cubre la canibalización de categoría. Things MP ya está editado en www y el title cruzó a Drupal.”

---

## E3 — Medios + medición

| Entregable | Explicación humana |
|------------|-------------------|
| Manual de medios | Dice: hero mínimo X píxeles, peso máximo Y, cómo nombrar el archivo, ALT, poster de video. |
| `media:audit` / `media:fix` | Audit = nota. Fix = convierte la foto. Misma regla que el recuadro del CMS. |
| Score en `/admin/` | Quien edita ve si la foto está mal **antes** de publicar. |
| `whatsapp_click` | Para saber si la gente escribe por WA desde la web, sin mezclar el teléfono viejo. |

**Qué decir:**  
“También dejé el manual de fotos y video, el auditor y el score dentro del CMS.”

---

## E4 — Paquete para pasar

**Contexto:** Si Clever o Einel dicen “pásame eso”, no mandes el monorepo. Mandas la lista de la slide.

**Qué decir:**  
“Si quieren los archivos, esta es la carpeta: CSVs del bloque, sprint Drupal, clipboard, 301, manual de medios y este HTML.”

---

# Etapa F — Cierre (≈1 min)

**Qué decir:**  
“Eso es el lote, los tours, los blogs y los archivos. Preguntas.”

**No:** pedidos a Einel, “si me voy”, comparar al resto, “Drupal tiene que ganar”.

---

# Cómo poner / cambiar capturas

1. Las slides ya apuntan a `capturas-presentacion/01-….png` etc.  
2. **Reemplazar:** sobrescribe el PNG con el mismo nombre. Recarga Chrome (Ctrl+F5).  
3. **Agregar una nueva:** guarda el PNG en la carpeta, edita el HTML y copia un bloque:

```html
<div class="shot" data-label="Falta mi-archivo.png">
  <img src="capturas-presentacion/mi-archivo.png" alt="descripción"
       onerror="this.parentElement.classList.add('missing')" />
  <div class="cap">Texto bajo la foto</div>
</div>
```

4. **Capturas que faltan (opcionales):** `12-psi-…`, `13-gsc-…`, `14-rankmath-…`, `15-cms-media-score.png`, `16-cms-seo-chars.png` — instrucciones en `capturas-presentacion/README.md`.  
5. **Live vs captura:** si hay wifi estable, puedes cambiar a la pestaña del navegador en C1–D2; si no, las capturas bastan.

---

# Si te comen el tiempo (8 min)

Portada A → B1 + B2 (listas) → C1–C3 (Salkantay tres capas) → D1 (Things MP) → E1 + E2 (archivos) → F.

---

# Preguntas frecuentes

| Pregunta | Respuesta corta |
|----------|-----------------|
| ¿Cuántos clics trajo next.? | Ninguno a propósito: noindex. |
| ¿Subió el CTR de Things MP? | Todavía no tengo ventana GSC limpia para decir que sí. |
| ¿Drupal no tiene blogs? | Sí tiene: Things MP node 133, Circuit 3 también. |
| ¿Por qué no Belmond? | No está en el bloque 3. |
| ¿Cuándo pasa a www? | Cuando el checklist de cutover esté en verde; hoy la IP no debería indexarse. |
| ¿Y el video en el tour? | Poster + mp4 corto + subtítulos; no YouTube de hero (se come el LCP). Está en el manual de medios. |

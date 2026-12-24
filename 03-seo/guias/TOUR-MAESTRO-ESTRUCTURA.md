# Tour maestro — estructura + lecciones (2 sep 2026)

**Tour piloto oro:** Humantay Lake → http://147.135.114.64/tour/humantay-lake-full-day  
**Regla:** no “migrar feo y optimizar luego”. Eso es **doble trabajo**. Primero un tour perfecto; luego replicar la misma plantilla.

---

## 1. Playwright MCP — ¿habilitarlo?

| Pregunta | Respuesta |
|---|---|
| ¿Para qué sirve? | Automatizar Chrome/Chromium desde Cursor (clics, fills, loops) sin que yo maneje a mano cada paso del browser IDE |
| ¿Es mejor que cursor-ide-browser? | **Para 17 tours en lote: sí.** Para 1 piloto exploratorio: da igual |
| ¿Qué falló? | El MCP busca Chrome en `/opt/google/chrome/chrome` (no instalado en WSL) |
| ¿Puedo habilitarlo yo solo? | Parcial: instalo Playwright + Chromium en el repo. **Chrome de sistema / config MCP** a veces requiere que tú apruebes en Cursor Settings → MCP |
| ¿Qué usamos? | **Script local** `import-tour-to-drupal.mjs` con Chromium (mismo motor, sin depender del MCP). El MCP es opcional |

**Veredicto:** no bloquea. Prioridad = plantilla oro + script. Playwright MCP = nice-to-have después.

---

## 2. Migrar primero vs hacerlo bien de una

| Enfoque | Resultado |
|---|---|
| Migrar “tal cual” → optimizar después | Doble pase · 18×2 · pierdes el experimento vs compañeros |
| **Tour maestro perfecto → clonar estructura** | 1 pase por tour · calidad > cantidad · ganas el scorecard |

**Decisión:** hacer bien cada tour **una vez**, con plantilla fija. Humantay es el molde.

---

## 3. Tabs estándar (5) — nombres exactos en Drupal

| # | Tab label | Contenido |
|---|---|---|
| 1 | **Overview** | Highlights en 2 columnas + párrafo corto |
| 2 | **Itinerary** | Días en `<details>` (acordeón nativo, sin JS frágil) |
| 3 | **Included** | 2 cols: Included (✓ verde) / Not included (✗ rojo) |
| 4 | **Pricing** | Tabla limpia + nota USD |
| 5 | **What to Bring** | Checklist 2 cols con checks |

**Description** (campo principal) = resumen corto para cards (no el itinerario completo).

---

## 4. Lo que el theme debe hacer (Einer) vs lo que va en HTML

| Tema / Twig / CSS global | Tu HTML en tabs (Full HTML) |
|---|---|
| Sidebar no tapa texto (bug Amazon) | Checks, negritas, grids, tablas, acordeones |
| Cards Duration / Difficulty / Season | Trip details field (ya existe) |
| Gallery hero 1/N + thumbs | Media field (varias imágenes) |
| Badges Best Seller / Group | Classification flags |
| Pathauto `/tour/{slug}/` | Alias manual si Pathauto falla |

**Bug documentado:** en `discover-magic-amazon-rainforest-4-days` el sidebar tapa el itinerario. Eso **no se arregla pegando más HTML** — hay que reportarlo a Einel (contenedor main necesita `max-width` / grid correcto).

---

## 5. Lecciones de capturas (compañeros)

### Bien (copiar)
- 5 tabs: Overview · Itinerary · Included · Pricing · What to Bring
- Itinerary en acordeones por día
- Included en 2 columnas con iconos ✓ / ✗
- What to Bring en grid 2 cols con checks
- Pricing como tabla hotel × ocupación
- Trip details cards arriba (Duration, Type, Difficulty…)
- Galería multi-imagen (no 1 sola)

### Mal (evitar)
- Texto de borde a borde bajo el sidebar (Amazon)
- Itinerary en un solo bloque de párrafos sin estructura
- Tabs incompletos (solo 3)
- Precio / Duration contradictorios vs título
- Placeholder basura (`sds`)
- HTML sucio de Contact Form 7 / related tours dentro del tab Pricing

---

## 6. Completitud del export WP actual

| Dato | Estado pack viejo | Estado maestro |
|---|---|---|
| Title / SEO / meta | OK | OK |
| Description corta | OK | OK limpio |
| Itinerary | HTML roto Tourmaster | Acordeón limpio |
| Included / Not / Bring | Mezclado en 1 tab | Separado Included + What to Bring |
| Pricing | Contaminado CF7 | Tabla limpia |
| Precio card | 299 erróneo | **90** (WP live) |
| Galería | 1 imagen / favicons | 7 fotos Humantay optimizadas JPG |
| Overview highlights | No | Sí |
| Overview tab | No | Sí |

---

## 7. CSS embebido (clase `pgt-tour`)

Todo el HTML de tabs usa clases `pgt-*`. Si el theme permite `<style>` en Full HTML, va inline una vez; si lo strippea, pedir a Einel añadir el CSS al theme (copiar de `tour-maestro-styles.css`).

---

## 8. Checklist oro antes de clonar a los otros 17

```
[ ] 5 tabs con labels exactos
[ ] Description corta sin spans WP
[ ] Itinerary = details/summary por día
[ ] Included = 2 cols ✓/✗
[ ] What to Bring = 2 cols checks
[ ] Pricing = tabla + nota USD
[ ] Price field = precio WP real
[ ] Alias /tour/{slug}
[ ] SEO title + meta literales
[ ] ≥3 imágenes product (optimizadas)
[ ] Trip details: Duration, Difficulty, Max altitude, Tour type
[ ] Taxonomías: destino + Day Tours / Trek según caso
[ ] View público: sidebar NO tapa texto
[ ] Sin CF7 / related tours / favicons en body
```

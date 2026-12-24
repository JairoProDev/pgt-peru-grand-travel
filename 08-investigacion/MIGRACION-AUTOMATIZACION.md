# Automatización migración tours — decisión 2 sep 2026

**Problema:** rellenar a mano 18 Products en Drupal es absurdo: mismos campos, mismos lugares.  
**Hecho previo:** JSON:API en staging → 404 (Einel). No bloquea automatización por navegador.

### Piloto cerrado — Humantay (2 sep 2026)

| | |
|---|---|
| Público | http://147.135.114.64/tour/humantay-lake-full-day |
| Product | `#57` |
| SEO title / meta / alias `/tour/...` | OK |
| Precio card | US$ 90 (WP live; scrape 299 era error) |
| Tabs | Itinerary · Includes · Pricing |
| Script | `03-seo/scripts/import-tour-to-drupal.mjs` |
| Guía | `03-seo/scripts/README-import-tour-drupal.md` |

---

## Ranking de opciones

| Opción | Velocidad 18 tours | Reutilizable | Dependencia | Veredicto |
|---|---|---|---|---|
| **A. Script Playwright** lee pack local + llena formulario | ~1–2 h setup + ~2–4 min/tour | Sí (resto del equipo) | Login Drupal 1 vez | **GANADOR** |
| **B. Agente (yo) en browser MCP** tour a tour | Más lento por turno de chat | No | Sesión abierta | Solo **piloto** |
| **C. Esperar JSON:API Einel** | Ideal a largo plazo | Sí | Einel | Paralelo, no esperar |
| **D. Tú a mano** | ~10–11 h | No | Nada | **Descartado** |

---

## Por qué no “scrapear WP en vivo” cada vez

Ya tienes el pack:

```
03-seo/datos/wp-export-tours-jairo/{slug}.json
03-seo/datos/wp-export-tours-jairo/{slug}/drupal-paste/*.html
03-seo/datos/drupal-tour-seo-clipboard/TOURS-SEO-CLIPBOARD.md
```

El script **no necesita** volver a WP. Solo mapea pack → campos Drupal.

---

## Qué automatiza el script (fase 1)

| Campo | Fuente | ¿Auto? |
|---|---|---|
| Product title | `{slug}.json` → `title` | Sí |
| Description (CKEditor Source) | `00-description.html` | Sí |
| Tabs Itinerary / Includes / Pricing | `01` `02` `03` HTML | Sí |
| Price + SKU + USD | JSON | Sí |
| Metatag title + description | JSON / clipboard | Sí |
| URL alias `/tour/{slug}/` | JSON | Sí |
| Active product | fixed | Sí |
| Imágenes hero | URL WP → upload Media | Fase 2 (más frágil) |
| Taxonomías | JSON IDs / nombres | Fase 2 (hay que mapear a términos Drupal) |

**Fase 1 = 80% del trabajo repetitivo.** Imágenes + taxonomías = QA humano 2–5 min/tour o fase 2.

---

## Flujo recomendado (hoy)

```
1. Tú: login Drupal staging en el browser del agente (1 vez)
2. Yo: piloto Humantay con browser → capturo selectores exactos del form
3. Yo: escribo script Playwright en 03-seo/scripts/import-tour-to-drupal.mjs
4. Script: corre los 17 restantes en dry-run → luego --write
5. Tú: QA 2 min/tour (View + checklist) + marcar CSV
```

---

## Riesgos (honestos)

| Riesgo | Mitigación |
|---|---|
| CKEditor no acepta fill normal | Usar Source / `setData()` vía JS |
| Tabs paragraphs “Add another” | Clic explícito N veces |
| Duplicar tours ya existentes | Script busca por título/slug antes de Add |
| Sesión caduca | Re-login; guardar storageState |
| Staging cambia campos | Piloto falla → ajustas selectores 1 vez |

---

## Qué necesito de ti para arrancar

1. **OK para construir el script** (sí/no)
2. **Login Drupal** en el browser del agente (o usuario sin secretos en chat si prefieres pegar tú en el form de login)
3. Confirmar: **piloto = Humantay** (`humantay-lake-full-day`), no Salkantay
4. Opcional: ¿Einel sabe que vas a automatizar staging? (politically útil, no bloqueante)

---

## Mensaje a Einel (opcional)

> Voy a automatizar el alta de mis 18 tours vía Playwright contra el form Product (mismo flujo manual). Cuando activen JSON:API lo migraremos ahí. Si ya existe un product con slug WP, no duplico — edito.

---

*Reemplaza la regla vieja “contenido = 100% manual” de este mismo tema.*

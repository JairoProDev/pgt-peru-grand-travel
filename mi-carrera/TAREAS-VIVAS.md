# Tareas vivas — check diario

Marca `[x]` al terminar. **Añade** filas abajo; no borres historia.  
Mapa narrado: [`MAPA-TRABAJO-JAIRO.md`](MAPA-TRABAJO-JAIRO.md)  
Guía beta EN (paso a paso): `../pgt-web/docs/GUIA-VIVA-BETA-NEXT.md`

**Hoy:** 5 sep 2026. Briefing: [`../01-situacion/BRIEFING-5SEP-2026.md`](../01-situacion/BRIEFING-5SEP-2026.md) · CMS: [`../01-situacion/COMO-EDITAR-CMS.md`](../01-situacion/COMO-EDITAR-CMS.md)

**P0 ahora:** (1) que Areli / Lizet / Ricardo entren al CMS y filtren “mi parte” · (2) QA PageSpeed en `next.` · (3) no tocar `www`.

**Locale (5 sep, en deploy):** footer/nav/CTA/búsqueda ES+PT con rutas reales; ⌘K por mercado; lang switch on-path; hreflang tours/blogs; preview de imagen por URL; `poweredByHeader: false`. No clonar EN→ES (`/peru/` no existe en ES).

---

## Ahora mismo (orden)

| ☐ | # | Tarea | Por qué | Hecho cuando |
|---|---|-------|---------|--------------|
| [x] | N1 | CNAME `next` en WHM | Beta sin tocar www | Zona: `next` → `cname.vercel-dns.com` TTL 14400 |
| [x] | N2 | Vercel domain + env + redeploy | SSL + canonical `next.` | Domains add + SITE_URL + ENV=next · 200/noindex |
| [ ] | N3 | **QA manual** en https://next.perugrandtravel.com | Confiar ante Clever | Tabla FASE 1 en `PASOS-SOLO-JAIRO.md` |
| [x] | N4 | **GTM:** `whatsapp_click` → GA4 (`G-NTXD373H4Q`) | Tag fired en Tag Assistant 3 sep | Versión 2 publicada |
| [x] | N4b | GA4: `whatsapp_click` = **evento clave** (estrella) | KPI Clever | Nombre OK; flujo UI puede decir “proof of concept” hasta que lleguen hits del stream EN |
| [x] | N4c | Confirmar en Tiempo real desde `next.` | Flujo EN recibe el evento | `whatsapp_click: 1` en Resumen tiempo real 3 sep |
| [ ] | N3 | **QA manual** en https://next.perugrandtravel.com | Confiar ante Clever | Tabla FASE 1 en `PASOS-SOLO-JAIRO.md` |
| [ ] | N5 | Ticket Banahosting (opcional) load 47–58 | cPanel 500 | Error ID `381fb3f66720c` |
| [x] | N6 | Presentación 4 sep / plan SEO Clever | Capas SEO + next. + scorecard | `PRESENTACION-4SEP-DEMO-LIVE.md` + canvas `presentacion-4sep-demo` |
| [ ] | N7 | WhatsApp pacto ~25 sep | Congelar S/ 5.000 | captura (no Git) |

---

## Pendiente humano / equipo

| ☐ | Quién | Tarea |
|---|-------|-------|
| [ ] | Jairo | QA + GTM conversión |
| [ ] | Jairo | WhatsApp pacto 25 sep |
| [ ] | Jairo | Avisar NAS `linux_admin` a Ricardo |
| [ ] | Einel | CSS tour maestro + product #68 |
| [ ] | Ricardo | Tarifario 2026 antes de `precios:apply` |
| [ ] | Lizet | Landings Ads ON |
| [ ] | Clever | 3 `.pe` + OK cutover www (después) |
| [ ] | Jairo | Team Vercel PGT + Pro **antes** de www |

---

## Cutover EN — no hacer todavía

| ☐ | Ítem |
|---|------|
| [ ] | Cambiar A/`www` a Vercel |
| [ ] | Apagar WP EN / Banahosting |

---

## Hecho reciente

| ☐ | Ítem |
|---|------|
| [x] | Zona DNS leída completa: MX Google, SPF RD+SendGrid, next CNAME |
| [x] | https://next.perugrandtravel.com vivo (SSL, noindex, canonical) |
| [x] | Snapshot rollback documentado en `GUIA-VIVA-BETA-NEXT.md` |

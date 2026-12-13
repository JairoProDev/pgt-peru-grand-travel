# Guía Vaultwarden — clics exactos (UI en español)

**URL:** https://192.168.1.87  
**Admin:** https://192.168.1.87/admin  
**OMV (NAS):** http://192.168.1.87  
**CSV listos (en tu PC, no en git):**

| Archivo | Qué trae | Usa primero |
|---|---|---|
| `C:\Users\jairo\Downloads\PGT-Vaultwarden-import-CRITICOS-only.csv` | 33 ítems (hosting, dominios, WP, cPanel) | **Sí — empieza aquí** |
| `C:\Users\jairo\Downloads\PGT-Vaultwarden-import-bitwarden.csv` | 175 ítems (todo el Excel 28 ago) | Después, si críticos salió bien |

Estructura = carpetas/colecciones: `00-critico-owners`, `10-web-wp-admin`, `11-web-cpanel`, `12-web-blog`, `20-rrss`, …

---

## A. Crear la organización (dónde está el botón)

En tu pantalla, columna **FILTROS** (izquierda del listado vacío):

1. Debajo de **Mi caja fuerte**
2. Clic en **+ Nueva organización**
3. Nombre: `PGT`
4. Tu email de billing da igual en self-hosted → sigue / Create
5. Cuando termine, en FILTROS verás **PGT** además de “Mi caja fuerte”

Eso es la org de la empresa. “Mi caja fuerte” = solo tuya.

---

## B. Importar el CSV (recomendado: críticos)

1. Menú izquierdo → **Herramientas** → **Import**  
   (o el botón **+ Import passwords** del checklist)
2. **Destino / Target:** elige la organización **PGT** (no “Mi caja fuerte” si quieres compartir luego)
3. **Formato:** `Bitwarden (csv)`
4. **Choose File** → selecciona  
   `PGT-Vaultwarden-import-CRITICOS-only.csv`
5. **Import data**
6. Vuelve a **Cajas fuertes** → filtro **PGT** → deberías ver ~33 logins en carpetas `00-…`, `10-…`, `11-…`

Si el import solo permite “Mi caja fuerte”, importa ahí: las **folder** del CSV crean carpetas; luego puedes mover a la org.

---

## C. Después del import

1. Abre 1 ítem (ej. Banahosting) → comprueba usuario/URL (no pegues la pass en chats).
2. Invita a Ricardo: org **PGT** → miembros / Members → Invite (o `/admin` → Invite User).
3. Cuando Clever + Ricardo tengan cuenta: https://192.168.1.87/admin → Settings → **desactivar signups**.

---

## D. Checklist “Get started”

| Paso UI | Qué hacer |
|---|---|
| Create your account | Ya está (1 of 3) |
| Import your passwords | Sección B (CSV críticos) |
| Install the browser extension | Extensión Bitwarden → Self-hosted → `https://192.168.1.87` |

---

## Límites (sé transparente con Ricardo)

- CSV = Excel del **28 ago**, no los cambios del **~10 sep**.
- `99-archivo` en el CSV completo = filas dudosas / correos sueltos → revisar luego.
- Aún **no** está listo para las 20 personas: falta org compartida + invitaciones + cerrar registros.

## Orden sugerido hoy

1. **+ Nueva organización** → `PGT`  
2. Import **CRITICOS** CSV  
3. Enseñar a Ricardo esos 33 ítems  
4. Import completo solo si críticos OK  
5. Ricardo reescribe claves de ayer  

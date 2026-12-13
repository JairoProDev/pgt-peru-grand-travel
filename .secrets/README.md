# Credenciales PGT (local — no subir al repo)

Coloca aquí archivos que **nunca** deben ir a Git.

## Archivos esperados

| Archivo | Para qué |
|---------|----------|
| `google-service-account.json` | GA4 + GSC scripts y MCPs (read-only) |
| `gdrive-oauth-atendimento/
gdrive-oauth-marketing/` | Tokens OAuth del MCP Drive (se crea al autorizar) |

## Service account — permisos en consolas Google

1. **GA4** → Admin → Property access → añadir email del SA como **Viewer**
2. **Search Console** → Settings → Users → añadir email del SA como **Full** o **Restricted**
3. **Drive** (opcional SA): compartir carpetas `TARIFARIO…` / `Unbranded 2026` con el email del SA

## OAuth Drive (recomendado para atendimento@)

El MCP `@isaacphi/mcp-gdrive` abre login en navegador la primera vez.  
Usa cuenta **atendimento@** para tarifarios y **marketing@** para SEO.

Guía completa: `pgt-web/docs/INTEGRACIONES.md`

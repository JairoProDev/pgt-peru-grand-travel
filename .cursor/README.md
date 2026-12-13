# MCP en workspace `pgt`

Cursor carga `.cursor/mcp.json` al abrir **esta carpeta** como workspace.

## Servidores

| Nombre | Para qué |
|---|---|
| `google-analytics` | GA4 vía service account |
| `google-search-console` | GSC vía service account |
| `google-drive-atendimento` | Drive tarifarios (OAuth) |
| `google-drive-marketing` | Drive marketing@ (OAuth) |

## Si no aparecen en el chat del agente

1. Workspace = carpeta `pgt` (no solo un archivo suelto).
2. **Cursor Settings → MCP → Reload** en cada servidor (o reinicia Cursor).
3. Drive OAuth: `scripts/mcp/run-gdrive-mcp.sh` debe cargar `CLIENT_ID` de `../pgt-web/.env.mcp`. Si falla, ver stderr en MCP panel.
4. GA/GSC: service account en `.secrets/google-service-account.json` + vars en `pgt-web/.env.mcp`.

## Por qué a veces “no están” en una sesión

Cursor solo expone MCPs que **arrancaron bien**. Si `npx @isaacphi/mcp-gdrive` fallaba por falta de `CLIENT_ID` (config vieja), el namespace no aparece. Desde 2 sep 2026 el wrapper bash corrige eso.

Guía completa: `../pgt-web/docs/GUIA-CONEXION-GOOGLE.md`

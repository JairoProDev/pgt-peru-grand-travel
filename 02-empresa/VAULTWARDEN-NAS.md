# Vaultwarden en NAS — implementación (11 sep 2026)

**Estado:** corriendo en LAN oficina  
**Dónde:** OMV `marketingpgt` · `192.168.1.87`  
**Por qué NAS (no VPS Drupal):** demo rápida, $0, no toca el stack de migración; solo red local (más seguro mientras no haya VPN/HTTPS público).

## URLs (oficina / WiFi PGT)

| Uso | URL |
|---|---|
| Cofre (web) | https://192.168.1.87 |
| Panel admin Vaultwarden | https://192.168.1.87/admin |
| Cliente Bitwarden | Self-hosted → `https://192.168.1.87` |
| Panel OMV (NAS) | http://192.168.1.87 |

Chrome: aviso de certificado → **Avanzado → Continuar**.  
**Importante:** cofre = **https** · OMV = **http** (puertos distintos; ya no uses `:8443`).

**Notas locales (token admin, no git):**  
`C:\Users\jairo\Downloads\PGT-Vaultwarden-DEMO-11sep.txt`

## Qué se instaló

| Pieza | Detalle |
|---|---|
| Runtime | Podman 5.4 (`openmediavault-podman` plugin) |
| Contenedor | `vaultwarden/server:latest` · nombre `vaultwarden` |
| Puerto | **443** HTTPS (sin escribir puerto en la URL) |
| Datos | `/srv/dev-disk-by-uuid-0da19aaf-…/vaultwarden/data` |
| Systemd | `container-vaultwarden.service` (enable) |
| Signups | **abiertos** para la demo → **cerrar** después |

Disco **Z:** sigue siendo `\\192.168.1.87\Marketing` (media). El cofre **no** vive en Z; vive en carpeta `vaultwarden/` del mismo disco.

## Guion demo (5–8 min para Ricardo)

**Guía con clics (español):** `02-empresa/VAULTWARDEN-GUIA-UI.md`

1. Abrir https://192.168.1.87 → aceptar certificado → cuenta creada.
2. En **FILTROS** → **+ Nueva organización** → nombre `PGT`.
3. **Herramientas → Import** → destino PGT → formato Bitwarden (csv) → archivo críticos en Downloads.
4. Mostrar 1 login (Banahosting / WP). Contraste: Sheet se borró; aquí revocas usuario.
5. Invitar Ricardo → luego cerrar signups en `/admin`.

CSV (secretos, solo PC):  
`Downloads\PGT-Vaultwarden-import-CRITICOS-only.csv` (33) ·  
`Downloads\PGT-Vaultwarden-import-bitwarden.csv` (175).


## Operación rápida (SSH `linux_admin`)

```bash
sudo podman ps | grep vaultwarden
sudo systemctl status container-vaultwarden.service
sudo podman logs -f vaultwarden
```

Backup sugerido (cron diario): copiar `vaultwarden/data` → `vaultwarden/backup/YYYY-MM-DD/`.

## Seguridad — hacer hoy

1. Cambiar password panel OMV `admin` (la usada en setup era conocida / por defecto).
2. Cambiar password de `linux_admin` (se usó una temporal para sudo en el setup).
3. No exponer puerto 443/Vaultwarden a Internet (router/NAT).
4. Tras crear owners: Admin → desactivar nuevos registros.
5. No guardar el Excel de accesos otra vez en Drive compartido; migrar al cofre.

## NAS vs VPS Drupal

| | NAS (elegido) | VPS Drupal |
|---|---|---|
| Riesgo a migración | Bajo | Medio (mismo host que prod/staging) |
| Acceso fuera de oficina | Solo LAN (falta Tailscale/VPN) | Fácil con HTTPS |
| Demo a Ricardo | Ideal | Más lento de justificar |

Si más adelante necesitan casa/viaje: Tailscale en el NAS o mover el contenedor al VPS con HTTPS.

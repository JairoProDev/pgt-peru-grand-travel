#!/usr/bin/env bash
# Start Drive MCP with OAuth from pgt-web/.env.mcp (same as pgt-web workspace).
set -euo pipefail
PGT_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
ENV_FILE="$PGT_ROOT/../pgt-web/.env.mcp"
CREDS_DIR="${1:?usage: run-gdrive-mcp.sh <creds-dir>}"

if [[ -f "$ENV_FILE" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "$ENV_FILE"
  set +a
fi

export GDRIVE_CREDS_DIR="$CREDS_DIR"
export CLIENT_ID="${CLIENT_ID:-$GOOGLE_OAUTH_CLIENT_ID}"
export CLIENT_SECRET="${CLIENT_SECRET:-$GOOGLE_OAUTH_CLIENT_SECRET}"

if [[ -z "${CLIENT_ID:-}" || -z "${CLIENT_SECRET:-}" ]]; then
  echo "Missing CLIENT_ID/CLIENT_SECRET — check $ENV_FILE" >&2
  exit 1
fi

exec npx -y @isaacphi/mcp-gdrive

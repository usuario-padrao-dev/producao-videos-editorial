#!/usr/bin/env bash
# Instalador Linux/macOS — Plugin Antigravity: producao-videos-editorial
set -euo pipefail

PLUGIN_NAME="producao-videos-editorial"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_ROOT="${HOME}/.gemini/config/plugins"
TARGET_DIR="${TARGET_ROOT}/${PLUGIN_NAME}"

echo "=== Instalando plugin '${PLUGIN_NAME}' em ${TARGET_DIR} ==="
mkdir -p "${TARGET_ROOT}"
rm -rf "${TARGET_DIR}"
mkdir -p "${TARGET_DIR}"

cp -r "${SCRIPT_DIR}/"* "${TARGET_DIR}/"
rm -rf "${TARGET_DIR}/.git"
chmod +x "${TARGET_DIR}/scripts/"*.py "${TARGET_DIR}/install.sh"

echo "Plugin instalado com sucesso em: ${TARGET_DIR}"
echo "Abra uma nova conversa no Antigravity para ativar globalmente."

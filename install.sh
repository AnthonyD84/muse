#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${PROJECT_DIR}/.venv"
CONFIG_DIR="${HOME}/.config/yt2mp3"
CONFIG_FILE="${CONFIG_DIR}/config.toml"
TEMPLATE_FILE="${PROJECT_DIR}/yt2mp3.config.toml"

python3 -m venv "${VENV_DIR}"
"${VENV_DIR}/bin/python" -m pip install --upgrade pip
"${VENV_DIR}/bin/python" -m pip install -e "${PROJECT_DIR}"

mkdir -p "${CONFIG_DIR}"
if [[ ! -f "${CONFIG_FILE}" ]]; then
  cp "${TEMPLATE_FILE}" "${CONFIG_FILE}"
  echo "Created config at ${CONFIG_FILE}"
else
  echo "Config already exists at ${CONFIG_FILE}"
fi

cat <<EOF

Install complete.

Use the tool with:
  ${VENV_DIR}/bin/yt2mp3 "https://www.youtube.com/watch?v=VIDEO_ID"

Optional: add to your shell profile for global use:
  export PATH="${VENV_DIR}/bin:\$PATH"

Edit default folder in:
  ${CONFIG_FILE}
EOF

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
command -v python3 >/dev/null || { echo "Installe python3 et python3-venv."; exit 1; }
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_structure.py
.venv/bin/zensical build --clean --strict
.venv/bin/python scripts/check_build.py
.venv/bin/python -m pip freeze > .versions-local.txt
printf '\nSocle compilé. Pour démarrer : bash scripts/serve.sh\n'

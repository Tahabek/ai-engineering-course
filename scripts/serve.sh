#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
[[ -x .venv/bin/zensical ]] || { echo "Exécute d'abord bash scripts/setup.sh"; exit 1; }
exec .venv/bin/zensical serve

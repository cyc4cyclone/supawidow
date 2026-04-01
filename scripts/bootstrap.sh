#!/bin/zsh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

cd "$ROOT"
uv python install 3.11
if [ ! -x "$ROOT/.venv/bin/python" ]; then
  uv venv --python 3.11
fi
source .venv/bin/activate
uv pip install -e .
uv pip install pip-audit pytest

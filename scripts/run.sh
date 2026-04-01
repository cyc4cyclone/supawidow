#!/bin/zsh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -x "$ROOT/.venv/bin/python" ]; then
  "$ROOT/scripts/bootstrap.sh" >/dev/null
fi

source "$ROOT/.venv/bin/activate"
python -m supawidow.cli "$@"

#!/bin/zsh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="$HOME/.codex/skills/supawidow"

mkdir -p "$HOME/.codex/skills"
rm -rf "$TARGET"
ln -s "$ROOT" "$TARGET"
printf 'Installed skill at %s\n' "$TARGET"

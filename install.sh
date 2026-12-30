#!/bin/sh
# Copy the two skills. Stops before copying if either one already exists.
set -eu
case "${1:-}" in
  codex) target="${CODEX_HOME:-$HOME/.codex}/skills" ;;
  claude) target="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" ;;
  *) echo "usage: sh install.sh codex|claude" >&2; exit 2 ;;
esac
source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)/skills
for name in stylefusion stylegallery; do
  if [ -e "$target/$name" ] || [ -L "$target/$name" ]; then
    echo "already exists: $target/$name (move it first; nothing was copied)" >&2
    exit 1
  fi
done
mkdir -p "$target"
for name in stylefusion stylegallery; do
  cp -R "$source_dir/$name" "$target/$name"
  echo "installed: $target/$name"
done

#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz
# SPDX-License-Identifier: Apache-2.0
#
# Install the agents and skills of this repository into a Claude Code config
# directory by copying them.
#
#   ./install.sh                 # user scope: ~/.claude
#   ./install.sh --project DIR   # project scope: DIR/.claude
#   ./install.sh --dry-run       # show what would happen
#   ./install.sh --force         # overwrite files that differ
#
# Existing files that differ are never overwritten without --force.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${HOME}/.claude"
DRY_RUN=0
FORCE=0

while [ $# -gt 0 ]; do
  case "$1" in
    --project) [ $# -ge 2 ] || { echo "--project needs a directory" >&2; exit 2; }
               TARGET="$2/.claude"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --force)   FORCE=1; shift ;;
    -h|--help) sed -n '5,13p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

copy() {  # copy SRC DST
  local src="$1" dst="$2"
  if [ -e "$dst" ] && cmp -s "$src" "$dst"; then
    echo "unchanged  $dst"; return
  fi
  if [ -e "$dst" ] && [ "$FORCE" -ne 1 ]; then
    echo "SKIPPED    $dst (differs; use --force to overwrite)"; return
  fi
  echo "install    $dst"
  if [ "$DRY_RUN" -eq 0 ]; then
    mkdir -p "$(dirname "$dst")"
    cp "$src" "$dst"
  fi
}

for f in "$REPO_DIR"/agents/*.md; do
  copy "$f" "$TARGET/agents/$(basename "$f")"
done
for d in "$REPO_DIR"/skills/*/; do
  name="$(basename "$d")"
  for f in "$d"*; do
    copy "$f" "$TARGET/skills/$name/$(basename "$f")"
  done
done

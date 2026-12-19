#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "auto-sync: $(date -u +'%Y-%m-%d %H:%M:%S UTC')"
fi
git pull --rebase origin main
git push origin main

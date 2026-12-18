#!/usr/bin/env bash
set -e
cd /root/companies/damian/data/danza
git pull --rebase origin main || true
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "auto-sync: $(date -u +'%Y-%m-%d %H:%M:%S UTC')"
fi
git push origin main || true

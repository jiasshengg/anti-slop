#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
rsync -a --delete --exclude='.agents/***' "$root/SKILL.md" "$root/references" "$root/.agents/skills/anti-slop/"

#!/usr/bin/env bash
# VoiceForge -- start the local server on 127.0.0.1:7436
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  ./.venv/bin/pip install -q --upgrade pip
  ./.venv/bin/pip install -q -r requirements.txt
fi

export VOICEFORGE_PORT="${VOICEFORGE_PORT:-7436}"
exec ./.venv/bin/python server/app.py

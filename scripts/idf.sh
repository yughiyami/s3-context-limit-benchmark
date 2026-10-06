#!/usr/bin/env bash
# Runs idf.py for the firmware from Git Bash on Windows.
# ESP-IDF refuses to activate when MSYS variables leak into PowerShell, so they are dropped here.
set -euo pipefail

FW_DIR="$(cd "$(dirname "$0")/../firmware" && pwd -W 2>/dev/null || pwd)"
IDF_DIR="${IDF_DIR_WIN:-$HOME/esp/esp-idf-v5.4.1}"
IDF_DIR_WIN="$(cygpath -w "$IDF_DIR" 2>/dev/null || echo "$IDF_DIR")"

env -u MSYSTEM -u MSYSTEM_PREFIX -u MINGW_PREFIX powershell -NoProfile -Command \
  "Remove-Item Env:MSYSTEM -ErrorAction SilentlyContinue; . '$IDF_DIR_WIN\\export.ps1' *> \$null; Set-Location '$FW_DIR'; idf.py $*; exit \$LASTEXITCODE"

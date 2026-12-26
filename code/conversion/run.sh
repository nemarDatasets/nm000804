#!/usr/bin/env bash
# Usage: bash code/conversion/run.sh <external OSF directory> <new output directory> [work directory]
# Place the pinned archive at Data/rawData/rawData.zip inside the OSF directory.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
SOURCE=$(realpath "$1")
OUT=$(realpath -m "$2")
WORK=$(realpath -m "${3:-$(mktemp -d)}")
cd "$HERE/scripts"
python3 "$HERE/reproduce.py" --id osf_wspz4 --source "$SOURCE" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/osf_wspz4.json" --commit c23d9f42a1

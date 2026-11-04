#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:-$(mktemp -d)}"
KEEP_ROOT="${MUSE_DEMO_KEEP_ROOT:-0}"
cleanup() {
  if [[ "$KEEP_ROOT" != "1" && "$1" != "0" ]]; then rm -rf "$ROOT"; fi
}
trap 'cleanup $?' EXIT

export PYTHONPATH="$(cd "$(dirname "$0")/.." && pwd)/src"
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

python3 -m muse_glasses.cli init --root "$ROOT"
cp "$PROJECT_ROOT/support/assets/muse-capture-comic.png" "$ROOT/inbox/capture.jpg"
python3 -m muse_glasses.cli scan --root "$ROOT/inbox"
python3 -m muse_glasses.cli process --root "$ROOT" --dry-run

printf '\nDemo complete. No files were moved because this was a dry run.\n'
printf 'To inspect the temporary root, rerun with MUSE_DEMO_KEEP_ROOT=1.\n'

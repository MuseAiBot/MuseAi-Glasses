#!/usr/bin/env bash
set -euo pipefail
ROOT="${1:-runtime}"
python -m muse_glasses.cli process --root "$ROOT" --dry-run

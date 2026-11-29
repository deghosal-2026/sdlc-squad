#!/bin/sh
# Generate session bundles: usage/bundles/<role>-<skill>.md
#
# Thin wrapper kept so `make bundles` and existing habits keep working. The logic, and
# the one definition of the load order, live in Python: scripts/build_bundles.py reads
# sdlc_squad.LOAD_ORDER, the same source `sdlc-squad prompt` uses.
#
# Usage: scripts/build-bundles.sh [output-dir]
set -eu
root="$(cd "$(dirname "$0")/.." && pwd)"
exec python3 "$root/scripts/build_bundles.py" "$@"

#!/usr/bin/env bash
# Run all tests, then render every sample card: into samples/ with the default fonts, into a
# temporary folder with STATCARD_FONT_DIR (other font files can change pixels slightly).
set -euo pipefail
cd "$(dirname "$0")"
python3 -m unittest discover -s tests -v
out=samples
if [ -n "${STATCARD_FONT_DIR:-}" ]; then out="$(mktemp -d)"; fi
for f in samples/*.json; do python3 statcard.py "$f" "$out/$(basename "${f%.json}").png" >/dev/null; done
echo "cards: $out"
echo "verify: ok"

#!/usr/bin/env bash
# Run all tests, then re-render every sample card into samples/.
set -euo pipefail
cd "$(dirname "$0")"
python3 -m unittest discover -s tests -v
for f in samples/*.json; do python3 statcard.py "$f" "${f%.json}.png" >/dev/null; done
echo "verify: ok"

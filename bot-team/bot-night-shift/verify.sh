#!/usr/bin/env bash
# One-command check for bot-night-shift.
set -euo pipefail
cd "$(dirname "$0")"

echo "1. tests"
python3 -m unittest discover -s tests -q

echo "2. example pool format"
python3 tools/pool.py check example/pool-example.md

echo "3. SKILL.md front matter"
head -1 SKILL.md | grep -qx -- '---'
grep -q '^name: bot-night-shift$' SKILL.md
grep -q '^description: ' SKILL.md

echo "4. no em dashes"
if grep -rn $(printf '\xe2\x80\x94') --include='*.md' --include='*.py' --include='*.sh' . ; then
  echo "FAIL: em dash found"; exit 1
fi

echo "verify: all ok"

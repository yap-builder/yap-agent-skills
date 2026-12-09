#!/usr/bin/env bash
# One-command check for shipped-skipped.
set -euo pipefail
cd "$(dirname "$0")"

echo "1. tests"
python3 -m unittest discover -s tests -q

echo "2. example report"
python3 tools/review.py example/week.json > /tmp/shipped-skipped-report.md
diff -u example/report.md /tmp/shipped-skipped-report.md || { echo "FAIL: example/report.md is stale, rerun tools/review.py"; exit 1; }

python3 tools/review.py example/counts-week.json > /tmp/shipped-skipped-counts.md
diff -u example/counts-report.md /tmp/shipped-skipped-counts.md || { echo "FAIL: example/counts-report.md is stale, rerun tools/review.py"; exit 1; }
echo '{bad' > /tmp/shipped-skipped-bad.json
if python3 tools/review.py /tmp/shipped-skipped-bad.json 2>&1 | grep -q Traceback; then echo "FAIL: traceback on bad JSON"; exit 1; fi
echo '{"items": null, "counts": [{"bot": "x", "sent": true}]}' > /tmp/shipped-skipped-bad2.json
if python3 tools/review.py /tmp/shipped-skipped-bad2.json 2>&1 | grep -q Traceback; then echo "FAIL: traceback on malformed JSON"; exit 1; fi

echo "3. SKILL.md front matter"
head -1 SKILL.md | grep -qx -- '---'
grep -q '^name: shipped-skipped$' SKILL.md
grep -q '^description: ' SKILL.md

echo "4. no em dashes"
if grep -rnI $(printf '\xe2\x80\x94') --include='*.md' --include='*.py' --include='*.sh' --include='*.json' . ; then
  echo "FAIL: em dash found"; exit 1
fi

echo "verify: all ok"

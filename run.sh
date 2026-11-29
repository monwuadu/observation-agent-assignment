#!/usr/bin/env bash
# One command: full unattended run, then the dashboard.
#   ./run.sh            run (skips finished work) and serve on :8765
#   ./run.sh --no-serve run only
# Uses the logged-in Claude Code subscription. No API key is read or needed.
set -euo pipefail
cd "$(dirname "$0")"
unset ANTHROPIC_API_KEY   # make sure nothing silently bills an API account

mkdir -p out/runs
stamp=$(date -u +%Y%m%dT%H%M%SZ)
start=$(date +%s)

claude -p "/observe" \
  --settings .claude/run-settings.json \
  --permission-mode acceptEdits \
  --output-format stream-json --verbose \
  > "out/runs/${stamp}.jsonl"

python3 -m obs status
echo "run took $(( $(date +%s) - start ))s; transcript: out/runs/${stamp}.jsonl"

if [[ "${1:-}" != "--no-serve" ]]; then
  python3 -m obs serve
fi

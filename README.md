# Observation agent

One command reads all 3,240 messages, finds the recurring processes, ranks the automation opportunities in hours and dollars, cites every claim verbatim, drafts artifacts for the biggest opportunities, and serves a dashboard.

```bash
./run.sh                 # unattended run through Claude Code (`claude -p /observe`), then the dashboard at http://localhost:8765
python3 -m obs serve     # dashboard only, from the committed run output
python3 -m pytest -q     # tests; no model, no network
python3 -m obs verify -n 40   # pull 40 random shipped claims and re-check them against the raw files
```

Inside an interactive Claude Code session, `/observe` does the same run and `/spot-check` audits it.

| Where | What |
|---|---|
| `obs/` | deterministic core: parsing, dedupe, injection guard, sharding, citation validation, evidence-quality rules, arithmetic, report, server |
| `.claude/` | the runtime: `commands/observe.md` (orchestrator), `agents/` (extractor, clusterer, drafter), `settings.json` (validation hook and permissions), `run-settings.json` (run-time lockdown) |
| `dashboard/index.html` | the dashboard (single file, no build step) |
| `out/` | this run's output: `report.md`, `data.json`, `artifacts/`, `run_log.jsonl` |
| `work/` | cached intermediate state: shards, extractions, labels, taxonomy. Committed so a re-run does no repeated model work. |
| `NOTES.md` | how it was built, and where it is most likely wrong |

First time on a machine: run `claude` once in this folder and accept the trust prompt. Until then Claude Code ignores the project's permission allow-list, and an unattended run would stall on permission prompts.

Requirements: Python 3.10+, `pytest` for tests, and Claude Code logged in to a subscription. No API key is used: `run.sh` unsets `ANTHROPIC_API_KEY`.

The original brief is in [ASSIGNMENT.md](ASSIGNMENT.md).

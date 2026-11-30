# Observation agent: project rules for Claude Code

This repo reads a 3,240-message email archive, finds where the company loses time, and proves every claim. Claude Code is the runtime: `/observe` (or `./run.sh` unattended) drives it.

## Division of labour (do not blur it)
| Deterministic code (`obs/`) | Model (subagents in `.claude/agents/`) |
|---|---|
| parsing, dates, dedupe, sharding | reading messages and judging what work they show |
| quote validation against raw files, evidence-quality rules (`obs/evidence.py`) | choosing a verbatim quote |
| counting, hours, dollars, ranking | grouping activity labels into processes |
| action threshold (which opportunities get an artifact) | writing the artifact text |
| report rendering, dashboard server | |

A model never produces a number that ships. A quote that does not appear verbatim in `corpus/<id>` never ships. If you catch yourself wanting to make a model compute, count or "fix" data, change code instead and add a test.

## Context budget
- The corpus is about 30 context windows. The orchestrator never reads shards, extracts or artifacts; it acts on the JSON from `python3 -m obs ...` and the subagents' one-line replies.
- Each `shard-extractor` gets one shard of about 130k characters (about 33k tokens) and writes its result to disk. Shard size is `SHARD_CHARS` in `obs/config.py`.
- The `process-clusterer` sees only the deduplicated activity-label list, not messages.
- Each `artifact-drafter` sees one job file of about 14 evidence quotes, not the corpus.

## Caching / re-runs
Everything is keyed by content hash: the corpus fingerprint, each shard's hash (inside its extract), the label-set hash (inside the taxonomy), and each artifact job's hash (on line 1 of the artifact). `python3 -m obs prepare|labels|estimate` reports only what is still pending, so a re-run on an unchanged corpus dispatches zero subagents.

## Working on the code
- `python3 -m pytest -q` must pass without network access or a model.
- Assumptions (minutes per touch, automatable share, thresholds) live only in `obs/config.py`. The dashboard renders them verbatim.
- Do not edit anything under `corpus/`.

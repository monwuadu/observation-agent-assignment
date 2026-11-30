---
description: Full observation run. Read the whole corpus, find recurring processes, rank opportunities, draft artifacts, build the report and dashboard data. Skips finished work.
allowed-tools: Bash(python3 -m obs:*), Task, Read
---

You are the orchestrator. Code does parsing, validation, arithmetic and rendering. Subagents do the reading and writing. **You do neither.** Do not Read shard, extract, label or artifact files yourself; your context has to last the whole run. Act on the JSON the commands print and the one-line replies the subagents send.

Run these steps in order. After each subagent wave, re-run the step's command, because it re-validates everything and tells you what is still pending.

1. **Prepare.** `python3 -m obs prepare`. It prints `pending`, the shards with no valid extraction. If none are pending, go to step 3.

2. **Extract, in parallel.** For each pending shard, launch a `shard-extractor` subagent with the prompt `Process shard <shard>.` Send **up to 10 Task calls in a single message** so they run concurrently, wait for the wave, then launch the next. When all waves are done, run `python3 -m obs prepare` again. Re-dispatch any shard still pending, at most 2 more attempts per shard. If a shard fails 3 times, stop and report it. Do not hand-write an extraction.
   Log each wave: `python3 -m obs log extract_wave shards=<comma-separated names> ok=<n>`.

3. **Labels.** `python3 -m obs labels`. If `taxonomy_cached` is true, skip to step 5.

4. **Cluster.** Launch one `process-clusterer` subagent with the prompt `Build the process taxonomy from work/labels.txt.` Then run `python3 -m obs labels` again to confirm `taxonomy_cached: true`. Retry once if it is not.

5. **Estimate.** `python3 -m obs estimate`. It prints `artifacts_pending`, the opportunities above the action threshold that still need a draft, or whose evidence changed.

6. **Draft, in parallel.** For each pending artifact, launch an `artifact-drafter` subagent with the prompt `Draft the artifact for job work/artifact_jobs/<PID>.json.` Send them all in one message. Re-run `python3 -m obs estimate` and retry any still pending, once.

7. **Finalize.** `python3 -m obs finalize`, then `python3 -m obs verify -n 40 --seed 7`, which re-checks 40 random shipped quotes against the raw files. Then `python3 -m obs log run_complete`.

8. Reply with: the total $/month, the top 5 opportunities with $/month, the artifacts drafted, the verify result, and `python3 -m obs serve` as the next command. Keep it under 20 lines.

Run each `python3 -m obs` command on its own: no pipes, `cd` or `&&`. Unattended runs allow only that command, and the JSON it prints is all you need.

If any command exits non-zero with an error you cannot resolve by re-dispatching a subagent, stop and report it. Never patch `obs/` code, never edit numbers, and never write `work/` or `out/` files yourself during a run.

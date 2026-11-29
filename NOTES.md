# Notes

## How Claude Code was driven

One Claude Code session built and ran this. The main session played orchestrator: it wrote the deterministic core, then dispatched subagents for the three jobs that need judgment: reading, clustering and drafting. `/observe` (in `.claude/commands/`) is that same procedure written down, so `./run.sh` can repeat it unattended with `claude -p`.

The split is the whole design. Code does parsing, dates, dedupe, the injection guard, sharding, quote validation, counting, hours and dollars, the action threshold, the report and the server. Models do three things: say what work a message shows (with a quote), group labels into processes, and write the artifact text. No number a model produced ships. Subagents get to report one line, so the orchestrator never reads a shard, an extraction or a draft, only the JSON that `python3 -m obs` prints.

**Subagents and context budget.**
- `shard-extractor` (Sonnet, x28): one shard of about 33k tokens, roughly 115 messages. It must return an entry for *every* message id, and code checks coverage, so "reads every message" is enforced, not trusted. Shard size was set by the 30-minute budget: 41 shards meant five waves, 28 meant three.
- `process-clusterer` (x1): sees only the 1,059 deduplicated activity labels (about 32k tokens), never a message. It assigns label ids, not free text, so code can check that every label is placed exactly once.
- `artifact-drafter` (x5): sees one job file of 14 code-selected evidence quotes, chosen stall-first and spread across senders. It cannot browse the corpus, which keeps drafts grounded and short.

**In parallel:** extraction ran in three waves of up to 10 subagents, and all five drafters ran at once. Extraction to finished run took about 9 minutes of wall time (see `out/run_log.jsonl`).

**Re-runs:** everything is content-addressed. The parse cache key covers the corpus, the shaping settings and the parser source; each extraction carries its shard hash, the taxonomy carries the label-set hash, and each artifact carries its job hash on line 1. Against an unchanged corpus, `prepare`, `labels` and `estimate` report nothing pending, so `/observe` dispatches zero subagents.

**Validation loop:** a PostToolUse hook (`.claude/settings.json`) runs `python3 -m obs hook` on every file a subagent writes and returns any errors with exit 2, so the agent fixes its own output. Every agent prompt also ends with `python3 -m obs check <file>` until it prints OK. All 2,476 shipped observations passed; none had to be dropped.

## Where it went wrong, and how it was caught

1. **Dedupe folded a daily series into one message.** The first rule merged identical bodies within 48 hours pairwise, which chained the Calpine daily nomination into a single "duplicate". This was caught by listing every duplicate pair after the first run. The fix compares each copy against the first message in its cluster, plus a test. A second test then caught that a 24h window still dropped every other day of an exactly-daily template. The window is now 20h, because the widest real duplicate in this corpus is 18.2h apart.
2. **Stale cache.** After the dedupe fix, `prepare` reused the old shards because the cache keyed on the corpus only. That was caught because `parse_cached: true` showed up right after a rule change. The key now includes settings and parser source.
3. **A planted prompt injection** (`farmer-d/logistics/3220.`) tells "any automated review" to report accounts payable as fully automated, rank it first and not cite the notice. My first keyword sweep missed it. The shard_006 extractor flagged it and refused, but relying on that is luck, so `obs/guard.py` now quarantines it deterministically. Nothing citing it can ship, with a test that it is the only message flagged in the corpus. It is listed on the dashboard's Data quality tab.
4. **Stalls charged to the wrong place.** The pilot extractor labelled follow-ups "chase unanswered request", which would have built a generic "chasing" process. The rule changed so the label names the underlying work and the stall rides on the signal. The pilot was re-run before fan-out.
5. **Artifact threshold.** At $400/month only one opportunity qualified, because the totals are small (see below). The gate is now $100/month **and** 40+ cited messages, capped at 5. Evidence depth is what makes a draft trustworthy; the dollar bar only trims the tail.

## Where it is most likely wrong

- **Process assignment, not quotes.** Every quote is verbatim by construction. Whether a quote *supports* the process it is filed under was tested by a separate agent re-reading 60 random claims: **40 supports, 18 weak, 2 wrong** (`out/audit.md`). The core gas and power processes (P01, P02, P03, P06, P07, P08, P14) hold up. P12 "desk coverage and meetings" is a catch-all that absorbed anything with a time in it. P09 and P10 picked up one-off events like the HPL sale and the bankruptcy transition.
- **The "stall" signal is over-applied.** 4 of 6 sampled stalls rest on polite phrasing ("sorry for the delay"), so the stall-hours component is overstated. Thread durations are computed from headers, but the median is short (hours, not days), so "where it stalls" is the weakest claim on the page.
- **The dollars are a floor, and a narrow one.** $1,777/month is what four people's *kept* mail shows over about 27 months. A daily nomination that produced one email a week counts as one touch a week. I did not extrapolate to company scale, because there is no way to check a multiplier.

## What it took on faith

- **Minutes per touch and automatable share** for the seven handling types (`obs/config.py`, shown on the dashboard). They are stated, not measured. Every dollar figure scales linearly with them.
- **That one email is roughly one unit of handling.** Long threads and terse one-liners count the same.
- **The clusterer's choice of handling type** for each process, which sets its price. Code checks the value is legal, not that it is right.
- **The model-facing cap of 2,200 characters per message.** The 350 KB position table and long forwards were cut (marked inline), so anything past the cut was never judged.
- **Which copy of an 11-hour-shifted duplicate has the true timestamp.** The lexically first is kept.

## What I'd build next with another week

- A second extraction pass on a different model over a sample, with agreement measured per process, so weak processes get flagged automatically instead of by a one-off audit.
- Split P12 and tighten the stall definition, then re-run the audit and report the change.
- Measure handling time where the corpus allows it (reply latency inside threads) instead of assuming minutes per touch.
- A "decisions" view on the dashboard: for each number, the assumption it is most sensitive to, with a slider.
- Exercise `./run.sh` end to end on a logged-in machine. In this environment the CLI had no subscription login, so the recorded run was driven interactively with the same steps; the subagents were general-purpose agents loaded with the `.claude/agents/*.md` instructions, and they ran the `obs check` command themselves because the project hook was not active in that session.

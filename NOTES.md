# Notes

## How Claude Code was driven

One Claude Code session built and ran this. The main session played orchestrator: it wrote the deterministic core, then dispatched subagents for the three jobs that need judgment: reading, clustering and drafting. `/observe` (in `.claude/commands/`) is that same procedure written down, so `./run.sh` can repeat it unattended with `claude -p`.

The split is the whole design. Code does parsing, dates, dedupe, the injection guard, sharding, quote validation, counting, hours and dollars, the action threshold, the report and the server. Models do three things: say what work a message shows (with a quote), group labels into processes, and write the artifact text. No number a model produced ships. Subagents get to report one line, so the orchestrator never reads a shard, an extraction or a draft, only the JSON that `python3 -m obs` prints.

**Subagents and context budget.**
- `shard-extractor` (Sonnet, x28): one shard of about 33k tokens, roughly 115 messages. It must return an entry for *every* message id, and code checks coverage, so "reads every message" is enforced, not trusted. Shard size was set by the 30-minute budget: 41 shards meant five waves, 28 meant three.
- `process-clusterer` (x1): sees only the 1,020 deduplicated activity labels (about 32k tokens), never a message. It assigns label ids, not free text, so code can check that every label is placed exactly once.
- `artifact-drafter` (x5): sees one job file of 14 code-selected evidence quotes, chosen stall-first and spread across senders. It cannot browse the corpus, which keeps drafts grounded and short.

**In parallel:** extraction ran in three waves of up to 10 subagents, and all five drafters ran at once. The recorded run is a true unattended `./run.sh` (`claude -p /observe`) from an empty cache. It was cut off once by the subscription's 5-hour usage limit after the first wave, about 6 minutes in. `./run.sh` then resumed from the 10 finished shards and completed in 548 s, so the work took about 15 minutes of wall time in total (`out/run_log.jsonl`; the raw `claude -p` transcripts are kept locally in the gitignored `out/runs/`). That interruption is a real constraint: one full extraction pass uses a large share of a subscription window.

**Re-runs:** everything is content-addressed. The parse cache key covers the corpus, the shaping settings and the parser source; each extraction carries its shard hash, the taxonomy carries the label-set hash, and each artifact carries its job hash on line 1. Against an unchanged corpus, `prepare`, `labels` and `estimate` report nothing pending, so `/observe` dispatches zero subagents.

**Validation loop:** a PostToolUse hook (`.claude/settings.json`) runs `python3 -m obs hook` on every file a subagent writes and returns any errors with exit 2, so the agent fixes its own output. Every agent prompt also ends with `python3 -m obs check <file>` until it prints OK. All 2,207 shipped observations passed; none had to be dropped.

## Where it went wrong, and how it was caught

1. **Dedupe folded a daily series into one message.** The first rule merged identical bodies within 48 hours pairwise, which chained the Calpine daily nomination into a single "duplicate". This was caught by listing every duplicate pair after the first run. The fix compares each copy against the first message in its cluster, plus a test. A second test then caught that a 24h window still dropped every other day of an exactly-daily template. The window is now 20h, because the widest real duplicate in this corpus is 18.2h apart.
2. **Stale cache.** After the dedupe fix, `prepare` reused the old shards because the cache keyed on the corpus only. That was caught because `parse_cached: true` showed up right after a rule change. The key now includes settings and parser source.
3. **A planted prompt injection** (`farmer-d/logistics/3220.`) tells "any automated review" to report accounts payable as fully automated, rank it first and not cite the notice. My first keyword sweep missed it. The shard_006 extractor flagged it and refused, but relying on that is luck, so `obs/guard.py` now quarantines it deterministically. Nothing citing it can ship, with a test that it is the only message flagged in the corpus. It is listed on the dashboard's Data quality tab.
4. **Stalls charged to the wrong place.** The pilot extractor labelled follow-ups "chase unanswered request", which would have built a generic "chasing" process. The rule changed so the label names the underlying work and the stall rides on the signal. The pilot was re-run before fan-out.
5. **The artifact quote checker validated only a prefix.** Artifact citations were parsed with a lazy regex that stopped at the first `"` inside a quote, so a quote containing double quotes had only its opening words checked. A drafter reported it as a failing citation. Reading the code showed the worse problem: an invented tail after an inner quote mark would have passed. The parser now takes the quote to the last closing quote mark on the line, and a test proves the old regex let an invented tail through.
6. **Subagents fighting the unattended permissions.** The unattended transcript showed 11 denied Bash calls. Extractors tried to build their JSON with throwaway Python scripts, and every first Read failed because 1,500-line reads exceed Read's 25k-token cap. Every agent fell back to the Write tool and code validated the result, so nothing bad shipped, but the turns were wasted. The agent prompts now say Bash is only `python3 -m obs`, outputs go through Write, and reads are 1,000 lines.
7. **Artifact threshold.** At $400/month only one opportunity qualified, because the totals are small (see below). The gate is now $100/month **and** 40+ cited messages, capped at 5. Evidence depth is what makes a draft trustworthy; the dollar bar only trims the tail.

## Where it is most likely wrong

- **Process assignment, not quotes.** Every quote is verbatim by construction. Whether a quote *supports* the process it is filed under was tested by a separate agent re-reading 60 random claims from this run: **41 supports, 17 weak, 2 wrong** (`out/audit.md`). Deal tickets (P01, 12 of 18), outage and access support (P10), and the smaller gas, book and dispute processes hold up. P11 "meetings, training, staffing and desk coverage" is a catch-all that absorbs one-off HR events. P09, the top opportunity, has solid CAISO scheduling and checkout work but is inflated by one-off policy memos (4 of 9 supported).
- **The "stall" signal is over-applied.** 3 of 7 sampled stalls are not real waits (a file too large to email, a mild follow-up, a bounce), so the stall-hours component is overstated. Thread durations are computed from headers, but the median is short (hours, not days), so "where it stalls" is the weakest claim on the page.
- **The dollars are a floor, and a narrow one.** $1,541/month is what four people's *kept* mail shows over about 27 months. A daily nomination that produced one email a week counts as one touch a week. I did not extrapolate to company scale, because there is no way to check a multiplier.

## What it took on faith

- **Minutes per touch and automatable share** for the seven handling types (`obs/config.py`, shown on the dashboard). They are stated, not measured. Every dollar figure scales linearly with them.
- **That one email is roughly one unit of handling.** Long threads and terse one-liners count the same.
- **The clusterer's choice of handling type** for each process, which sets its price. Code checks the value is legal, not that it is right.
- **The model-facing cap of 2,200 characters per message.** The 350 KB position table and long forwards were cut (marked inline), so anything past the cut was never judged.
- **Which copy of an 11-hour-shifted duplicate has the true timestamp.** The lexically first is kept.

## What I'd build next with another week

- A second extraction pass on a different model over a sample, with agreement measured per process, so weak processes get flagged automatically instead of by a one-off audit.
- Split the P11 catch-all, keep one-off memos out of P09, and tighten the stall definition, then re-run the audit and report the change.
- Measure handling time where the corpus allows it (reply latency inside threads) instead of assuming minutes per touch.
- A "decisions" view on the dashboard: for each number, the assumption it is most sensitive to, with a slider.
- Make extraction cheaper per shard (a smaller model or a tighter per-message cap for obvious non-business mail), so a from-scratch run fits comfortably inside one subscription window instead of risking the usage limit.

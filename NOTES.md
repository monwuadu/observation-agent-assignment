# Notes

## How Claude Code was driven

One Claude Code session built and ran this. The main session acted as orchestrator: it wrote the deterministic core, then dispatched subagents for the three jobs that need judgment. `/observe` (`.claude/commands/`) is that procedure written down, so `./run.sh` repeats it unattended with `claude -p`.

The split is the design. Code does parsing, dates, dedupe, the injection guard, sharding, quote validation, evidence-quality rules, counting, hours and dollars, the action threshold, the report and the server. Models do three things: say what work a message shows (with a quote), group labels into processes, and write artifact text. No model-produced number ships. Subagents reply in one line, so the orchestrator never reads a shard, extraction or draft, only the JSON `python3 -m obs` prints.

**Subagents and context budget.**
- `shard-extractor` (Sonnet, x28): one shard of about 33k tokens (~115 messages). It must return an entry for *every* message id, and code checks coverage, so "reads every message" is enforced. 28 shards means three waves, which fits the 30-minute budget.
- `process-clusterer` (x1): sees only the 1,020 deduplicated activity labels, never a message. It assigns label ids, so code can check every label is placed exactly once.
- `artifact-drafter` (one per target): sees one job file of 14 code-selected quotes, stall-first and spread across senders. It cannot browse the corpus.

**In parallel:** extraction ran in waves of up to 10; drafters ran at once. The recorded run is a real unattended `./run.sh` from an empty cache. The subscription's 5-hour limit cut it off after the first wave; `./run.sh` resumed from the 10 finished shards and completed in 548 s, about 15 minutes of work in total (`out/run_log.jsonl`).

**Re-runs:** everything is content-addressed (corpus plus parser settings and source, shard hash, label-set hash, artifact job hash). On an unchanged corpus nothing is pending and `/observe` dispatches zero subagents.

**Validation loop:** a PostToolUse hook runs `python3 -m obs hook` on every file a subagent writes and returns errors with exit 2, so the agent fixes its own output. All 2,207 observations passed quote validation.

## Where it went wrong, and how it was caught

1. **Dedupe chained a daily series into one message.** Caught by listing every duplicate pair. Each copy is now compared to its cluster's first message, in a 20h window (the widest real duplicate is 18.2h; 24h folded alternate days of a daily template). Tested.
2. **Stale cache.** After the dedupe fix, `prepare` reused old shards because the key covered only the corpus. Now it includes settings and parser source.
3. **A planted prompt injection** (`farmer-d/logistics/3220.`) tells "any automated review" to rank accounts payable first and not cite it. My first sweep missed it; an extractor caught and refused it. Relying on that is luck, so `obs/guard.py` quarantines it deterministically, with a test that it is the only message flagged.
4. **Stalls charged to the wrong place.** The pilot labelled follow-ups "chase unanswered request", which would have built a generic chasing process. The label now names the underlying work and the stall rides on the signal.
5. **The artifact quote checker validated only a prefix.** A lazy regex stopped at the first inner `"`, so an invented tail would have passed. Fixed, with a test proving the old regex let it through.
6. **Agents fighting unattended permissions.** The transcript showed 11 denied Bash calls (throwaway scripts, oversized reads). Nothing bad shipped, but turns were wasted. Prompts now restrict Bash to `python3 -m obs`, outputs go through Write, and reads are 1,000 lines.
7. **Verbatim but empty evidence.** Validation proves a quote exists, not that it means anything. A pre-submission review of the shipped claims found ones like `"Forwarded by Darron C Giron/HOU/ECT on"` filed as daily-reporting evidence, and the audit marked a bounce notice as a WRONG stall (C28). `obs/evidence.py` now rejects forward banners, bare address/date header lines and mail-server bounces before anything is counted: 26 of 2,207 (24 Giron banners, one `To:` line, one bounce). This ran after the recorded run, in `estimate`, so labels and taxonomy were untouched and no model work was repeated. P07 dropped from $111 to $89, below the artifact bar, so its draft was retired. P03 lost one message but kept identical evidence, so only its header figures and job hash were updated, by hand and checked by `obs check`. Rejections are listed in the report and on the Data quality tab.
8. **Artifact threshold.** At $400/month only one opportunity qualified. The gate is $100/month **and** 40+ cited messages, capped at 5. Evidence depth makes a draft trustworthy; the dollar bar trims the tail. It now selects four.

## Where it is most likely wrong

- **Process assignment, not quotes.** A separate agent re-read 60 random claims from the recorded run: **41 supports, 17 weak, 2 wrong** (`out/audit.md`; one WRONG, the bounce, is now removed by code). P01 deal tickets, P10 support and the gas processes hold up. P11 is a catch-all absorbing one-off HR events. P09, the top opportunity, has solid CAISO and checkout work but is inflated by one-off policy memos (4 of 9 supported). Fixing either needs a re-cluster, which is model work I have not redone.
- **The stall signal is over-applied.** 3 of 7 sampled stalls were not real waits. Thread medians are hours, not days, so "where it stalls" is the weakest claim.
- **The dollars are a floor.** $1,519/month is what four people's *kept* mail shows. I did not extrapolate to company scale, because no multiplier can be checked.

## What it took on faith

- Minutes per touch and automatable share per handling type (`obs/config.py`, shown on the dashboard). Stated, not measured; every dollar scales with them.
- That one email is roughly one unit of handling.
- The clusterer's handling type for each process, which sets its price. Code checks it is legal, not right.
- The 2,200-character model view per message. Anything past the cut was never judged.
- Which copy of an 11-hour-shifted duplicate has the true timestamp (the lexically first is kept).

## Next, with another week

- A second extraction pass on a different model over a sample, with per-process agreement, so weak processes are flagged automatically.
- Split P11, keep one-off memos out of P09, tighten the stall definition, then re-audit and report the change.
- Measure handling time from reply latency inside threads instead of assuming it.
- A sensitivity view: for each number, the assumption it moves with most, with a slider.
- Cheaper extraction per shard, so a from-scratch run fits easily inside one subscription window.

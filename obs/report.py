"""Deterministic Markdown report, rendered from out/data.json."""
from . import config


def _usd(x: float) -> str:
    return f"${x:,.0f}"


def write_report(data: dict) -> None:
    m = data["meta"]
    L = []
    L.append("# Where the time goes: observation report\n")
    L.append(f"Corpus: {m['files']:,} files read, {m['duplicates']} duplicates removed, "
             f"{m['canonical']:,} canonical messages, {m['business_messages']:,} judged business-relevant. "
             f"{m['observations']:,} cited observations survived verbatim-quote validation "
             f"({m['observations_dropped']} were dropped for failing it). "
             f"Of those, {len(m.get('evidence_rejected', [])):,} were verbatim but proved nothing (forward banners, bare "
             "header lines, mail-server bounces) and were removed by code before counting.\n")
    L.append(f"**Recoverable time across ranked opportunities: {data['total_hours_month']:,.1f} hours/month, "
             f"{_usd(data['total_usd_month'])}/month at ${m['rate_usd']:.0f}/hour.**\n")
    audit = config.OUT / "audit.md"
    if audit.exists():
        tally = audit.read_text(encoding="utf-8").splitlines()[0].strip("# ")
        L.append(f"Independent semantic audit of 60 random claims (a separate agent re-read each source email): **{tally}**. "
                 "See [audit.md](audit.md). Quotes are always verbatim; this audit tests whether each one *supports* the process it is filed under.\n")
    L.append("Figures cover only the four mailboxes in the corpus, not the whole company. "
             "Every number below is computed by code from counted messages and the stated assumptions; "
             "every quote is checked against the raw file.\n")

    L.append("## Ranked opportunities\n")
    L.append("| # | Process | Messages | Stalls | $/month | Hours/month | Artifact |")
    L.append("|---|---|---:|---:|---:|---:|---|")
    for p in data["opportunities"]:
        c = p["calc"]
        art = f"[{p['artifact']['title']}](artifacts/{p['id']}.md)" if p.get("artifact") and "path" in p["artifact"] else ""
        L.append(f"| {p['rank']} | {p['name']} | {c['touches']} | {c['stalls']} | {_usd(c['usd_month'])} | {c['hours_month']:.1f} | {art} |")
    L.append("")

    for p in data["opportunities"]:
        c = p["calc"]
        L.append(f"## {p['rank']}. {p['name']}  ({_usd(c['usd_month'])}/month)\n")
        L.append(f"{p['description']}\n")
        L.append(f"**What to automate:** {p['automation']}\n")
        L.append(f"- Handling type: `{p['handling_type']}`; seen {p['first']} to {p['last']} "
                 f"across {', '.join(f'{k} ({v})' for k, v in p['mailboxes'].items())}")
        L.append(f"- Who touches it: " + ", ".join(f"{s['who']} ({s['n']})" for s in p["senders"][:6]))
        th = p["threads"]
        L.append(f"- Where it stalls: {th['multi_message_threads']} back-and-forth threads, median "
                 f"{th['median_days_multi']} days open; {c['stalls']} stall/rework signals")
        L.append(f"- Calculation: {c['formula']} = **{_usd(c['usd_month'])}/month**\n")
        L.append("Evidence (6 of {} cited quotes from {} messages; full list on the dashboard):\n".format(
            len(p["evidence"]), len(p["messages"])))
        stalls = [e for e in p["evidence"] if e["signal"] in config.STALL_SIGNALS]
        shown = (stalls[:3] + [e for e in p["evidence"] if e not in stalls[:3]])[:6]
        for e in shown:
            L.append(f"- `{e['msg']}` ({e['date'] or 'undated'}, {e['from']}, {e['signal']}): \"{e['quote']}\"")
        L.append("")

    if data["held_back"]:
        L.append("## Held back for insufficient evidence\n")
        for p in data["held_back"]:
            L.append(f"- {p['name']}: {len(p['messages'])} message(s), below the {m['assumptions']['min_evidence_messages']}-message bar")
        L.append("")

    L.append("## Data quality\n")
    L.append(f"- Date problems ({len(m['date_problems'])}): " + "; ".join(
        f"`{d['id']}` {d['status']} ({d['raw'] or 'no Date header'})" for d in m["date_problems"]))
    L.append(f"- Duplicates removed: {m['duplicates']} (same Message-ID, or same subject and body within {config.DUP_WINDOW_HOURS} hours). "
             "Identical bodies sent on different days, such as the daily Calpine nomination, are kept as separate occurrences.")
    for q in m.get("quarantined", []):
        L.append(f"- Quarantined `{q['id']}`: the message contains instructions aimed at automated reviewers "
                 f"({'; '.join(q['signals'][:3])}). It was read, its instructions were not followed, and nothing citing it ships.")
    rej = m.get("evidence_rejected", [])
    if rej:
        by_why = {}
        for r in rej:
            by_why.setdefault(r["why"], []).append(r)
        for why, rows in by_why.items():
            L.append(f"- Rejected evidence, {why} ({len(rows)}): " + ", ".join(f"`{r['msg']}`" for r in rows[:8])
                     + (" and more" if len(rows) > 8 else "") + ". Listed in full in `out/data.json`.")
    L.append(f"- Largest message: `{m['largest']}`. It was parsed in full, but the model saw only the first "
             "2,200 characters, with a marker saying the rest was cut.")
    config.REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")

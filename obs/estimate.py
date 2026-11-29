"""Hours and dollars arithmetic. Pure functions, no model involvement, fully unit-tested."""
from __future__ import annotations

import statistics
from datetime import datetime

from . import config

DAYS_PER_MONTH = 30.4375


def span_months(dates: list[str]) -> float:
    ds = sorted(datetime.fromisoformat(d) for d in dates if d)
    if len(ds) < 2:
        return config.MIN_SPAN_MONTHS
    months = (ds[-1] - ds[0]).total_seconds() / 86400 / DAYS_PER_MONTH
    return max(months, config.MIN_SPAN_MONTHS)


def estimate(touches: int, stalls: int, dates: list[str], handling_type: str) -> dict:
    """Return the full calculation so every number on the dashboard can show its working."""
    ht = config.HANDLING_TYPES[handling_type]
    span = span_months(dates)
    monthly_touches = touches / span
    monthly_stalls = stalls / span
    handling_hours = monthly_touches * ht["minutes"] * ht["automatable"] / 60
    stall_hours = monthly_stalls * config.STALL_MINUTES * config.STALL_RECOVERABLE / 60
    hours = handling_hours + stall_hours
    return {
        "touches": touches,
        "stalls": stalls,
        "span_months": round(span, 2),
        "monthly_touches": round(monthly_touches, 2),
        "monthly_stalls": round(monthly_stalls, 2),
        "minutes_per_touch": ht["minutes"],
        "automatable": ht["automatable"],
        "stall_minutes": config.STALL_MINUTES,
        "stall_recoverable": config.STALL_RECOVERABLE,
        "handling_hours_month": round(handling_hours, 2),
        "stall_hours_month": round(stall_hours, 2),
        "hours_month": round(hours, 2),
        "rate_usd": config.BLENDED_RATE_USD,
        "usd_month": round(hours * config.BLENDED_RATE_USD, 2),
        "formula": (
            f"({touches} touches / {span:.2f} mo) x {ht['minutes']} min x {ht['automatable']:.0%} automatable"
            f" + ({stalls} stalls / {span:.2f} mo) x {config.STALL_MINUTES} min x {config.STALL_RECOVERABLE:.0%}"
            f" = {hours:.2f} h/mo x ${config.BLENDED_RATE_USD:.0f}"
        ),
    }


THREAD_GAP_DAYS = 14


def _is_reply(subject: str) -> bool:
    return subject.strip().lower().startswith(("re:", "re :", "fw:", "fwd:"))


def thread_stats(msgs: list[dict], key_fn) -> dict:
    """Where work stalls: back-and-forth threads (same normalized subject, containing a reply or
    forward, split wherever two messages are more than THREAD_GAP_DAYS apart).

    A template re-sent daily with an identical subject (and no replies) is a recurrence, not a
    stalled thread, so it does not count here.
    """
    by_key: dict[str, list[dict]] = {}
    for m in msgs:
        by_key.setdefault(key_fn(m["subject"]), []).append(m)
    rows = []
    for ms in by_key.values():
        ms = sorted(ms, key=lambda m: (m.get("date") or "9999", m["id"]))
        chains, cur, last = [], [], None
        for m in ms:
            d = datetime.fromisoformat(m["date"]) if m.get("date") else None
            if cur and d and last and (d - last).total_seconds() > THREAD_GAP_DAYS * 86400:
                chains.append(cur)
                cur = []
            cur.append(m)
            last = d or last
        chains.append(cur)
        for ch in chains:
            dated = [datetime.fromisoformat(m["date"]) for m in ch if m.get("date")]
            days = (max(dated) - min(dated)).total_seconds() / 86400 if len(dated) >= 2 else 0.0
            rows.append({"subject": ch[0]["subject"], "messages": len(ch), "days": round(days, 1),
                         "has_reply": any(_is_reply(m["subject"]) for m in ch),
                         "ids": [m["id"] for m in ch]})
    multi = [r for r in rows if r["messages"] >= 2 and r["has_reply"]]
    return {
        "threads": len(rows),
        "multi_message_threads": len(multi),
        "median_days_multi": round(statistics.median([r["days"] for r in multi]), 1) if multi else 0.0,
        "longest": sorted(multi, key=lambda r: (-r["messages"], -r["days"], r["subject"]))[:5],
    }

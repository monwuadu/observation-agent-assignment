"""Deterministic duplicate detection.

Two messages are duplicates when they share a Message-ID, or when their normalized subject
(reply/forward prefixes removed) and whitespace-normalized body are identical AND they are no
more than DUP_WINDOW_HOURS apart (or one of them has no usable date).

The time window matters: the Calpine daily nomination is sent with an identical body every
day. Those are separate occurrences of real work and must be counted, not collapsed.
"""
from __future__ import annotations

import hashlib
from datetime import datetime

from . import config
from .parse import norm_subject, norm_ws


def content_key(m: dict) -> str:
    payload = norm_subject(m["subject"]) + "\x00" + norm_ws(m["body"])
    return hashlib.sha1(payload.encode("utf-8", "replace")).hexdigest()


def _ts(m: dict) -> float | None:
    return datetime.fromisoformat(m["date"]).timestamp() if m.get("date") else None


def _rank(m: dict):
    # Canonical copy: prefer a usable date, then the stable lexical path.
    return (m.get("date_status") != "ok", m["id"])


def mark_duplicates(messages: list[dict]) -> list[dict]:
    """Sets m['dup_of'] (canonical id or None) and m['dup_reason'] on every message. Returns the list."""
    for m in messages:
        m["dup_of"], m["dup_reason"] = None, None

    by_id = {m["id"]: m for m in messages}
    parent = {m["id"]: m["id"] for m in messages}
    reason: dict[str, str] = {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b, why):
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        keep, drop = sorted([ra, rb], key=lambda i: _rank(by_id[i]))
        parent[drop] = keep
        reason.setdefault(drop, why)

    groups: dict[str, list[dict]] = {}
    for m in messages:
        if m["message_id"]:
            groups.setdefault("mid:" + m["message_id"], []).append(m)
    for g in groups.values():
        for other in g[1:]:
            union(g[0]["id"], other["id"], "same Message-ID")

    window = config.DUP_WINDOW_HOURS * 3600
    by_content: dict[str, list[dict]] = {}
    for m in messages:
        if norm_ws(m["body"]):
            by_content.setdefault(content_key(m), []).append(m)
    for g in by_content.values():
        # Anchor-based (not transitive): a message joins a cluster only if it is within the window
        # of that cluster's FIRST message. Pairwise chaining would fold a daily template into one.
        dated = sorted((m for m in g if _ts(m) is not None), key=lambda m: (_ts(m), m["id"]))
        undated = sorted((m for m in g if _ts(m) is None), key=lambda m: m["id"])
        anchor = None
        for m in dated:
            if anchor is not None and _ts(m) - _ts(anchor) < window:
                union(anchor["id"], m["id"], f"same subject+body within {config.DUP_WINDOW_HOURS}h")
            else:
                anchor = m
        target = dated[0] if dated else (undated[0] if undated else None)
        for m in undated:
            if target is not None and m is not target:
                union(target["id"], m["id"], "same subject+body, one copy undated")

    for m in messages:
        root = find(m["id"])
        if root != m["id"]:
            m["dup_of"] = root
            m["dup_reason"] = reason.get(m["id"], "duplicate")
    return messages

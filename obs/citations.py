"""Citation validation. A quote ships only if it occurs verbatim (whitespace-insensitive) in the raw file.

Matching is against the raw bytes on disk, which is what a reviewer will open. For the few
quoted-printable messages the decoded body is also accepted, since QP soft line breaks
("=\\n") split words in the raw file.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from . import config
from .parse import decode_body, norm_ws, read_raw

import email


@lru_cache(maxsize=None)
def _haystacks(msg_id: str, corpus_root: str) -> tuple[str, ...]:
    p = Path(corpus_root) / msg_id
    if not p.is_file():
        return ()
    raw = read_raw(p)
    decoded = decode_body(email.message_from_string(raw))
    return (norm_ws(raw), norm_ws(decoded))


def quote_in_message(msg_id: str, quote: str, corpus_root: Path = config.CORPUS) -> bool:
    q = norm_ws(quote or "")
    if len(q) < config.QUOTE_MIN_CHARS:
        return False
    return any(q in h for h in _haystacks(msg_id, str(corpus_root)))


def validate_extract(data, shard_meta: dict, corpus_root: Path = config.CORPUS):
    """Return (accepted_messages, fatal_errors, dropped_observations).

    fatal_errors make the whole shard pending again (bad JSON shape, wrong shard, coverage gaps).
    dropped_observations are individual observations that failed citation or schema checks;
    they are removed and logged, the rest of the shard is kept.
    """
    fatal, dropped, accepted = [], [], []
    if not isinstance(data, dict):
        return [], ["top level must be a JSON object"], []
    if data.get("shard") != shard_meta["name"]:
        fatal.append(f"shard must be {shard_meta['name']!r}, got {data.get('shard')!r}")
    if data.get("shard_hash") != shard_meta["hash"]:
        fatal.append(f"shard_hash must be {shard_meta['hash']!r} (copy it from the shard header), got {data.get('shard_hash')!r}")
    msgs = data.get("messages")
    if not isinstance(msgs, list):
        return [], fatal + ["'messages' must be a list"], []

    expected = set(shard_meta["ids"])
    seen = set()
    for i, rec in enumerate(msgs):
        if not isinstance(rec, dict) or "id" not in rec:
            fatal.append(f"messages[{i}] must be an object with an 'id'")
            continue
        mid = rec["id"]
        if mid not in expected:
            fatal.append(f"messages[{i}].id {mid!r} is not in this shard")
            continue
        if mid in seen:
            fatal.append(f"message {mid!r} appears twice")
            continue
        seen.add(mid)
        business = rec.get("business")
        if not isinstance(business, bool):
            fatal.append(f"{mid}: 'business' must be true or false")
            continue
        obs_out = []
        for j, ob in enumerate(rec.get("observations") or []):
            where = f"{mid} observations[{j}]"
            if not isinstance(ob, dict):
                dropped.append((where, "not an object"))
                continue
            act = ob.get("activity")
            sig = ob.get("signal")
            quote = ob.get("quote")
            if not isinstance(act, str) or not (3 <= len(act.split()) <= 9):
                dropped.append((where, f"activity must be 3-9 words, got {act!r}"))
                continue
            if sig not in config.SIGNALS:
                dropped.append((where, f"signal must be one of {config.SIGNALS}, got {sig!r}"))
                continue
            if not isinstance(quote, str) or not (config.QUOTE_MIN_CHARS <= len(norm_ws(quote)) <= config.QUOTE_MAX_CHARS):
                dropped.append((where, f"quote must be {config.QUOTE_MIN_CHARS}-{config.QUOTE_MAX_CHARS} chars"))
                continue
            if not quote_in_message(mid, quote, corpus_root):
                dropped.append((where, f"quote not found verbatim in {mid}: {quote[:80]!r}"))
                continue
            actors = [a for a in (ob.get("actors") or []) if isinstance(a, str)][:6]
            obs_out.append({"activity": act.strip().lower(), "signal": sig, "quote": quote.strip(), "actors": actors})
        accepted.append({"id": mid, "business": business, "observations": obs_out if business else []})

    missing = expected - seen
    if missing:
        fatal.append(f"{len(missing)} message(s) not covered, e.g. {sorted(missing)[:5]} - every message in the shard needs an entry")
    return accepted, fatal, dropped


def load_and_validate(path: Path, corpus_root: Path = config.CORPUS):
    name = path.stem
    meta_p = config.SHARDS / f"{name}.ids.json"
    if not meta_p.exists():
        return [], [f"no shard metadata for {name}"], []
    meta = json.loads(meta_p.read_text())
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        return [], [f"invalid JSON: {e}"], []
    return validate_extract(data, meta, corpus_root)


# --- artifacts -------------------------------------------------------------------------
# Artifacts cite evidence as lines of the form:  - [mailbox/folder/123.] "verbatim quote"
# The quote runs to the LAST closing quote mark on the line, so a quote that itself contains
# double quotes is validated whole. (A lazy match stopped at the first inner quote and only
# checked that prefix, leaving the rest of the shipped quote unverified.)
CITE_RE = re.compile(r'\[((?:[\w.-]+/)+\d+\.)\][ \t]*["“]([^\n]+)["”]')


def validate_artifact_text(text: str, corpus_root: Path = config.CORPUS):
    cites = CITE_RE.findall(text)
    errors = []
    if len(cites) < 3:
        errors.append(f"artifact must cite at least 3 messages as [id] \"quote\"; found {len(cites)}")
    from .guard import is_injection
    for mid, quote in cites:
        hay = _haystacks(mid, str(corpus_root))
        if hay and is_injection(hay[1]):
            errors.append(f"{mid} is quarantined (it contains instructions aimed at automated reviewers) and cannot be cited")
            continue
        if not quote_in_message(mid, quote, corpus_root):
            errors.append(f"citation not verbatim in {mid}: {quote[:80]!r}")
    return cites, errors

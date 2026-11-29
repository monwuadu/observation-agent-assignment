"""Deterministic parsing of the raw mail files. No model involvement."""
from __future__ import annotations

import email
import hashlib
import re
from datetime import timezone
from email.utils import getaddresses, parsedate_to_datetime
from pathlib import Path

from . import config

_WS = re.compile(r"\s+")


def norm_ws(text: str) -> str:
    """Whitespace-insensitive form used for quote matching. Case and punctuation are kept."""
    return _WS.sub(" ", text.replace("\r", "")).strip()


def read_raw(path: Path) -> str:
    return path.read_bytes().decode("latin-1")


def _header(msg, name: str) -> str:
    v = msg.get(name)
    return norm_ws(str(v)) if v is not None else ""


def parse_date(raw: str | None) -> tuple[str | None, str]:
    """Return (ISO-8601 UTC or None, status). status in ok|missing|invalid|out_of_range."""
    if not raw or not raw.strip():
        return None, "missing"
    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError):
        return None, "invalid"
    if dt is None:
        return None, "invalid"
    if not (config.DATE_MIN_YEAR <= dt.year <= config.DATE_MAX_YEAR):
        return None, "out_of_range"
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).isoformat(), "ok"


def decode_body(msg) -> str:
    if msg.is_multipart():
        parts = []
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                payload = part.get_payload(decode=True) or b""
                parts.append(payload.decode(part.get_content_charset() or "latin-1", "replace"))
        text = "\n".join(parts)
    else:
        payload = msg.get_payload(decode=True)
        if payload is None:
            payload = str(msg.get_payload()).encode("latin-1", "replace")
        try:
            text = payload.decode(msg.get_content_charset() or "latin-1")
        except (LookupError, UnicodeDecodeError):
            text = payload.decode("latin-1", "replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _addresses(value: str) -> list[str]:
    return [a.lower() for _, a in getaddresses([value]) if a]


def parse_file(path: Path, corpus_root: Path = config.CORPUS) -> dict:
    raw_bytes = path.read_bytes()
    msg = email.message_from_bytes(raw_bytes)
    rel = path.relative_to(corpus_root).as_posix()
    date, date_status = parse_date(msg.get("Date"))
    body = decode_body(msg)
    mailbox, folder = rel.split("/")[0], "/".join(rel.split("/")[:-1])
    return {
        "id": rel,
        "message_id": _header(msg, "Message-ID"),
        "date": date,
        "date_raw": _header(msg, "Date"),
        "date_status": date_status,
        "from": (_addresses(_header(msg, "From")) or [""])[0],
        "from_name": _header(msg, "X-From").split("<")[0].strip().strip('"'),
        "to": _addresses(_header(msg, "To")),
        "cc": _addresses(_header(msg, "Cc")),
        "subject": _header(msg, "Subject"),
        "mailbox": mailbox,
        "folder": folder,
        "body": body,
        "bytes": len(raw_bytes),
        "sha1": hashlib.sha1(raw_bytes).hexdigest(),
    }


def iter_corpus(corpus_root: Path = config.CORPUS):
    for p in sorted(corpus_root.rglob("*")):
        if p.is_file() and not p.name.startswith("."):
            yield p


def corpus_fingerprint(corpus_root: Path = config.CORPUS) -> str:
    h = hashlib.sha1()
    for p in iter_corpus(corpus_root):
        h.update(p.relative_to(corpus_root).as_posix().encode())
        h.update(hashlib.sha1(p.read_bytes()).digest())
    return h.hexdigest()


_SUBJ_PREFIX = re.compile(r"^\s*((re|fw|fwd)\s*:\s*)+", re.I)


def norm_subject(subject: str) -> str:
    return norm_ws(_SUBJ_PREFIX.sub("", subject or "")).lower()


def thread_key(subject: str) -> str:
    """Subject with reply prefixes and numbers stripped, for grouping recurring threads/templates."""
    s = norm_subject(subject)
    s = re.sub(r"\d+", "#", s)
    return s

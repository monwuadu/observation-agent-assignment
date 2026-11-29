"""Builds the model-facing shards. Deterministic and content-addressed so re-runs skip finished shards."""
from __future__ import annotations

import hashlib
import json
import re

from . import config


def model_view(m: dict) -> str:
    body = re.sub(r"[ \t]+", " ", m["body"])
    body = re.sub(r"\n[ \t]*(\n[ \t]*)+", "\n\n", body).strip()
    extra = ""
    if len(body) > config.MODEL_BODY_CHARS:
        extra = f"\n[... {len(body) - config.MODEL_BODY_CHARS:,} more characters of this message not shown ...]"
        body = body[: config.MODEL_BODY_CHARS]
    to = ", ".join(m["to"][:4]) + (f" (+{len(m['to']) - 4} more)" if len(m["to"]) > 4 else "")
    date = (m["date"] or "")[:10] or f"UNKNOWN ({m['date_status']})"
    sender = m["from"] + (f" ({m['from_name']})" if m.get("from_name") else "")
    return (
        f"=== MSG {m['id']}\n"
        f"Date: {date} | Folder: {m['folder']}\n"
        f"From: {sender}\nTo: {to}\nSubject: {m['subject']}\n\n{body}{extra}\n"
    )


def build_shards(messages: list[dict]) -> list[dict]:
    """Greedy, order-stable packing of canonical messages into shards under SHARD_CHARS."""
    canon = sorted((m for m in messages if not m["dup_of"]), key=lambda m: m["id"])
    shards, cur, size = [], [], 0
    for m in canon:
        v = model_view(m)
        if cur and size + len(v) > config.SHARD_CHARS:
            shards.append(cur)
            cur, size = [], 0
        cur.append((m["id"], v))
        size += len(v)
    if cur:
        shards.append(cur)
    out = []
    for i, items in enumerate(shards):
        text = "\n".join(v for _, v in items)
        h = hashlib.sha1(text.encode("utf-8", "replace")).hexdigest()[:12]
        out.append({"name": f"shard_{i:03d}", "hash": h, "ids": [mid for mid, _ in items], "text": text})
    return out


def write_shards(shards: list[dict]) -> None:
    config.SHARDS.mkdir(parents=True, exist_ok=True)
    keep = set()
    for s in shards:
        p = config.SHARDS / f"{s['name']}.md"
        header = (
            f"<!-- shard={s['name']} hash={s['hash']} messages={len(s['ids'])} -->\n"
            f"# {s['name']} ({len(s['ids'])} messages)\n\n"
        )
        p.write_text(header + s["text"], encoding="utf-8")
        (config.SHARDS / f"{s['name']}.ids.json").write_text(
            json.dumps({"name": s["name"], "hash": s["hash"], "ids": s["ids"]}, indent=0), encoding="utf-8")
        keep |= {p.name, f"{s['name']}.ids.json"}
    for stale in config.SHARDS.iterdir():
        if stale.name not in keep:
            stale.unlink()

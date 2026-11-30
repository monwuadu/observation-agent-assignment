"""Deterministic pipeline steps. The model-driven steps (extraction, clustering, drafting) happen in
Claude Code subagents between these calls; this module prepares their inputs, validates their
outputs, and does all the arithmetic."""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict

from . import config
from .citations import load_and_validate, validate_artifact_text
from .dedupe import mark_duplicates
from .estimate import estimate, thread_stats
from .evidence import rejection_reason
from .parse import corpus_fingerprint, iter_corpus, norm_subject, parse_file
from .runlog import Timer, log
from .shard import build_shards, write_shards


def _state() -> dict:
    return json.loads(config.STATE.read_text()) if config.STATE.exists() else {}


def _save_state(s: dict) -> None:
    config.WORK.mkdir(parents=True, exist_ok=True)
    config.STATE.write_text(json.dumps(s, indent=2))


def load_messages() -> list[dict]:
    with config.MESSAGES.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def _shard_metas() -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(config.SHARDS.glob("*.ids.json"))]


# --------------------------------------------------------------------------- 1. prepare
def prepare(force: bool = False) -> dict:
    with Timer() as t:
        # Cache key = corpus content + every setting and source file that shapes the shards.
        # (The first version keyed on the corpus only, so a dedupe-rule change silently reused stale shards.)
        h = hashlib.sha1(corpus_fingerprint().encode())
        h.update(repr((config.DUP_WINDOW_HOURS, config.MODEL_BODY_CHARS, config.SHARD_CHARS,
                       config.DATE_MIN_YEAR, config.DATE_MAX_YEAR)).encode())
        for src in ("parse.py", "dedupe.py", "shard.py"):
            h.update((config.ROOT / "obs" / src).read_bytes())
        fp = h.hexdigest()
        st = _state()
        cached = (not force and st.get("corpus_fp") == fp and config.MESSAGES.exists()
                  and any(config.SHARDS.glob("*.ids.json")))
        if not cached:
            msgs = [parse_file(p) for p in iter_corpus()]
            mark_duplicates(msgs)
            config.WORK.mkdir(parents=True, exist_ok=True)
            with config.MESSAGES.open("w", encoding="utf-8") as f:
                for m in msgs:
                    f.write(json.dumps(m) + "\n")
            write_shards(build_shards(msgs))
            st["corpus_fp"] = fp
            _save_state(st)
        msgs = load_messages()
        pending, done = [], 0
        for meta in _shard_metas():
            out = config.EXTRACT / f"{meta['name']}.json"
            ok = out.exists() and not load_and_validate(out)[1]
            if ok:
                done += 1
            else:
                pending.append({"shard": meta["name"], "hash": meta["hash"], "messages": len(meta["ids"]),
                                "input": f"work/shards/{meta['name']}.md", "output": f"work/extract/{meta['name']}.json"})
    dups = [m for m in msgs if m["dup_of"]]
    summary = {
        "files": len(msgs), "canonical": len(msgs) - len(dups), "duplicates": len(dups),
        "date_status": dict(Counter(m["date_status"] for m in msgs)),
        "shards_total": done + len(pending), "shards_done": done, "shards_pending": len(pending),
        "parse_cached": cached,
    }
    log("prepare", seconds=t.seconds, **summary)
    return {**summary, "pending": pending}


# --------------------------------------------------------------------------- 2. labels
def quarantined_ids() -> dict:
    """Messages the deterministic injection guard flags. Nothing citing them can ship."""
    from .guard import is_injection, scan
    out = {}
    for m in load_messages():
        text = m["subject"] + "\n" + m["body"]
        if is_injection(text):
            out[m["id"]] = scan(text)
    return out


def _collect_observations():
    metas = _shard_metas()
    quarantine = quarantined_ids()
    rows, dropped, fatal_shards = [], [], []
    for meta in metas:
        path = config.EXTRACT / f"{meta['name']}.json"
        if not path.exists():
            fatal_shards.append(meta["name"])
            continue
        accepted, fatal, drop = load_and_validate(path)
        if fatal:
            fatal_shards.append(meta["name"])
            continue
        dropped += [{"shard": meta["name"], "where": w, "why": y} for w, y in drop]
        for rec in accepted:
            for ob in rec["observations"]:
                if rec["id"] in quarantine:
                    dropped.append({"shard": meta["name"], "where": rec["id"], "why": "quarantined: instructions addressed to automated reviewers"})
                    continue
                rows.append({"msg": rec["id"], **ob})
    return rows, dropped, fatal_shards, len(metas)


def labels() -> dict:
    with Timer() as t:
        rows, dropped, fatal_shards, n = _collect_observations()
        if fatal_shards:
            res = {"ready": False, "error": f"{len(fatal_shards)} shard(s) not extracted/valid", "shards": fatal_shards}
            log("labels", seconds=t.seconds, **res)
            return res
        counts = Counter(r["activity"] for r in rows)
        ordered = sorted(counts, key=lambda a: (-counts[a], a))
        lab_ids = {a: f"L{i + 1:04d}" for i, a in enumerate(ordered)}
        sample = {}
        for r in rows:
            sample.setdefault(r["activity"], r["quote"][:110])
        lhash = hashlib.sha1("\n".join(ordered).encode()).hexdigest()[:12]
        payload = {"labels_hash": lhash, "count": len(ordered),
                   "labels": [{"id": lab_ids[a], "label": a, "n": counts[a], "example": sample[a]} for a in ordered]}
        config.LABELS.write_text(json.dumps(payload, indent=0), encoding="utf-8")
        # human/model-friendly view
        lines = [f"# activity labels  hash={lhash}  count={len(ordered)}", "# id | occurrences | label | example quote"]
        lines += [f"{lab_ids[a]} | {counts[a]} | {a} | {sample[a]}" for a in ordered]
        (config.WORK / "labels.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        with (config.WORK / "observations.jsonl").open("w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps({**r, "label_id": lab_ids[r["activity"]]}) + "\n")
        (config.WORK / "dropped_observations.json").write_text(json.dumps(dropped, indent=1))
        tax_ok, tax_err = validate_taxonomy()
        res = {"ready": True, "observations": len(rows), "dropped": len(dropped), "labels": len(ordered),
               "labels_hash": lhash, "taxonomy_cached": tax_ok, "taxonomy_errors": tax_err[:20]}
    log("labels", seconds=t.seconds, **res)
    return res


def validate_taxonomy():
    if not config.TAXONOMY.exists():
        return False, ["work/taxonomy.json does not exist yet"]
    if not config.LABELS.exists():
        return False, ["run `python3 -m obs labels` first"]
    lab = json.loads(config.LABELS.read_text())
    try:
        tax = json.loads(config.TAXONOMY.read_text())
    except json.JSONDecodeError as e:
        return False, [f"invalid JSON: {e}"]
    errs = []
    if tax.get("labels_hash") != lab["labels_hash"]:
        errs.append(f"labels_hash must be {lab['labels_hash']!r} (labels changed since this taxonomy was made)")
    valid = {x["id"] for x in lab["labels"]}
    seen = {}
    procs = tax.get("processes")
    if not isinstance(procs, list) or not (5 <= len(procs) <= 25):
        errs.append("'processes' must be a list of 5-25 processes")
        procs = procs if isinstance(procs, list) else []
    pids = set()
    for p in procs:
        pid = p.get("id", "?")
        if not (isinstance(pid, str) and pid.startswith("P") and pid[1:].isdigit()) or pid in pids:
            errs.append(f"bad or duplicate process id {pid!r}")
        pids.add(pid)
        for k in ("name", "description", "automation"):
            if not isinstance(p.get(k), str) or not p[k].strip():
                errs.append(f"{pid}: '{k}' is required")
        if p.get("handling_type") not in config.HANDLING_TYPES:
            errs.append(f"{pid}: handling_type must be one of {list(config.HANDLING_TYPES)}")
        for lid in str(p.get("labels", "")).split():
            if lid not in valid:
                errs.append(f"{pid}: unknown label {lid}")
            elif lid in seen:
                errs.append(f"label {lid} assigned to both {seen[lid]} and {pid}")
            else:
                seen[lid] = pid
    for lid in str(tax.get("not_a_process", "")).split():
        if lid in seen:
            errs.append(f"label {lid} is in not_a_process and in {seen[lid]}")
        seen.setdefault(lid, "-")
    missing = valid - set(seen)
    if missing:
        errs.append(f"{len(missing)} label(s) unassigned, e.g. {sorted(missing)[:8]}: put each in a process or in not_a_process")
    return not errs, errs


# --------------------------------------------------------------------------- 3. estimate
def _artifact_job_hash(job: dict) -> str:
    return hashlib.sha1(json.dumps(job, sort_keys=True).encode()).hexdigest()[:12]


def _artifact_status(pid: str, jhash: str):
    p = config.ARTIFACTS / f"{pid}.md"
    if not p.exists():
        return False, ["missing"]
    text = p.read_text(encoding="utf-8")
    if f"job={jhash}" not in text.splitlines()[0]:
        return False, ["stale: evidence changed since this draft"]
    _, errs = validate_artifact_text(text)
    return not errs, errs


def build() -> dict:
    with Timer() as t:
        ok, errs = validate_taxonomy()
        if not ok:
            res = {"ready": False, "errors": errs[:20]}
            log("estimate", seconds=t.seconds, **res)
            return res
        tax = json.loads(config.TAXONOMY.read_text())
        msgs = {m["id"]: m for m in load_messages()}
        obs = [json.loads(line) for line in (config.WORK / "observations.jsonl").open(encoding="utf-8")]
        label_to_proc = {lid: p["id"] for p in tax["processes"] for lid in p["labels"].split()}
        by_proc = defaultdict(list)
        rejected = []
        for o in obs:
            pid = label_to_proc.get(o["label_id"])
            if not pid:
                continue
            why = rejection_reason(o["quote"], msgs[o["msg"]])
            if why:   # verbatim but proves nothing: never counted, never shipped (see obs/evidence.py)
                rejected.append({"msg": o["msg"], "process": pid, "quote": o["quote"], "why": why})
                continue
            by_proc[pid].append(o)
        (config.WORK / "rejected_evidence.json").write_text(json.dumps(rejected, indent=1), encoding="utf-8")

        processes = []
        for p in tax["processes"]:
            evid = by_proc.get(p["id"], [])
            ids = sorted({o["msg"] for o in evid})
            pm = [msgs[i] for i in ids]
            stalls = sum(1 for o in evid if o["signal"] in config.STALL_SIGNALS)
            calc = estimate(len(ids), stalls, [m["date"] for m in pm], p["handling_type"])
            senders = Counter((m["from_name"] or m["from"]) for m in pm)
            evidence = []
            for o in sorted(evid, key=lambda o: (msgs[o["msg"]]["date"] or "", o["msg"])):
                m = msgs[o["msg"]]
                evidence.append({"msg": o["msg"], "quote": o["quote"], "signal": o["signal"], "activity": o["activity"],
                                 "date": (m["date"] or "")[:10] or None, "subject": m["subject"],
                                 "from": m["from_name"] or m["from"]})
            dated = sorted(m["date"] for m in pm if m["date"])
            processes.append({
                "id": p["id"], "name": p["name"], "description": p["description"],
                "handling_type": p["handling_type"], "automation": p["automation"],
                "messages": ids, "calc": calc,
                "first": dated[0][:10] if dated else None, "last": dated[-1][:10] if dated else None,
                "undated_messages": len(pm) - len(dated),
                "senders": [{"who": w, "n": n} for w, n in senders.most_common(8)],
                "mailboxes": dict(Counter(m["mailbox"] for m in pm)),
                "signals": dict(Counter(o["signal"] for o in evid)),
                "threads": thread_stats(pm, norm_subject),
                "evidence": evidence,
                "ships": len(ids) >= config.MIN_EVIDENCE_MESSAGES,
            })
        ranked = sorted((p for p in processes if p["ships"]), key=lambda p: -p["calc"]["usd_month"])
        for i, p in enumerate(ranked, 1):
            p["rank"] = i

        # Decide what to act on (deterministic threshold; see config + NOTES.md)
        config.ARTIFACT_JOBS.mkdir(parents=True, exist_ok=True)
        targets = [p for p in ranked if p["calc"]["usd_month"] >= config.ARTIFACT_MIN_USD_MONTH
                   and len(p["messages"]) >= config.ARTIFACT_MIN_EVIDENCE][: config.ARTIFACT_MAX]
        pending = []
        for f in config.ARTIFACT_JOBS.glob("*.json"):
            f.unlink()
        for p in targets:
            ev = _evidence_packet(p)
            job = {"process": {k: p[k] for k in ("id", "name", "description", "handling_type", "automation")},
                   "numbers": {k: p["calc"][k] for k in ("touches", "stalls", "monthly_touches", "hours_month", "usd_month")},
                   "senders": p["senders"][:5], "threads": p["threads"]["longest"][:3], "evidence": ev}
            jhash = _artifact_job_hash(job)
            job["job_hash"] = jhash
            (config.ARTIFACT_JOBS / f"{p['id']}.json").write_text(json.dumps(job, indent=1), encoding="utf-8")
            ok, errs = _artifact_status(p["id"], jhash)
            p["artifact_target"] = True
            if not ok:
                pending.append({"process": p["id"], "name": p["name"], "job": f"work/artifact_jobs/{p['id']}.json",
                                "output": f"out/artifacts/{p['id']}.md", "job_hash": jhash, "why": errs[:3]})
        config.OUT.mkdir(parents=True, exist_ok=True)
        (config.WORK / "processes.json").write_text(json.dumps(processes, indent=1), encoding="utf-8")
        res = {"ready": True, "processes": len(processes), "shipping": len(ranked),
               "evidence_rejected": len(rejected),
               "held_back": [p["id"] for p in processes if not p["ships"]],
               "total_usd_month": round(sum(p["calc"]["usd_month"] for p in ranked), 2),
               "artifact_targets": [p["id"] for p in targets], "artifacts_pending": pending}
    log("estimate", seconds=t.seconds, **{k: v for k, v in res.items() if k != "artifacts_pending"},
        artifacts_pending=[x["process"] for x in pending])
    return res


def _evidence_packet(p: dict, k: int = 14) -> list[dict]:
    """A diverse, bounded evidence set for the drafter: stalls first, then spread over senders."""
    ev = p["evidence"]
    stalls = [e for e in ev if e["signal"] in config.STALL_SIGNALS]
    rest = [e for e in ev if e["signal"] not in config.STALL_SIGNALS]
    picked, seen_msgs, seen_from = [], set(), Counter()
    for pool in (stalls, rest):
        for e in sorted(pool, key=lambda e: (seen_from[e["from"]], e["date"] or "", e["msg"])):
            if len(picked) >= k:
                break
            if e["msg"] in seen_msgs or seen_from[e["from"]] >= 3:
                continue
            picked.append(e)
            seen_msgs.add(e["msg"])
            seen_from[e["from"]] += 1
    return picked


# --------------------------------------------------------------------------- 4. finalize
def finalize() -> dict:
    from .report import write_report
    with Timer() as t:
        processes = json.loads((config.WORK / "processes.json").read_text())
        st = prepare_summary()
        artifacts = []
        for p in processes:
            p["artifact"] = None
            if not p.get("artifact_target"):
                continue
            job = json.loads((config.ARTIFACT_JOBS / f"{p['id']}.json").read_text())
            ok, errs = _artifact_status(p["id"], job["job_hash"])
            path = config.ARTIFACTS / f"{p['id']}.md"
            if ok:
                text = path.read_text(encoding="utf-8")
                title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), p["name"])
                p["artifact"] = {"path": f"out/artifacts/{p['id']}.md", "title": title,
                                 "citations": len(validate_artifact_text(text)[0])}
                artifacts.append(p["id"])
            else:
                p["artifact"] = {"error": errs[:3]}
        ranked = sorted((p for p in processes if p["ships"]), key=lambda p: p["rank"])
        lab = json.loads(config.LABELS.read_text())
        tax = json.loads(config.TAXONOMY.read_text())
        obs_n = sum(1 for _ in (config.WORK / "observations.jsonl").open())
        dropped = json.loads((config.WORK / "dropped_observations.json").read_text())
        rej_p = config.WORK / "rejected_evidence.json"
        rejected = json.loads(rej_p.read_text()) if rej_p.exists() else []
        data = {
            "meta": {
                **st,
                "observations": obs_n, "observations_dropped": len(dropped),
                "evidence_rejected": rejected,
                "labels": lab["count"], "noise_labels": len(str(tax.get("not_a_process", "")).split()),
                "rate_usd": config.BLENDED_RATE_USD,
                "audit": ((config.OUT / "audit.md").read_text(encoding="utf-8").splitlines()[0].strip("# ")
                          if (config.OUT / "audit.md").exists() else None),
                "assumptions": {"handling_types": config.HANDLING_TYPES, "stall_minutes": config.STALL_MINUTES,
                                "stall_recoverable": config.STALL_RECOVERABLE,
                                "min_evidence_messages": config.MIN_EVIDENCE_MESSAGES,
                                "min_span_months": config.MIN_SPAN_MONTHS,
                                "artifact_min_usd_month": config.ARTIFACT_MIN_USD_MONTH,
                                "artifact_min_evidence": config.ARTIFACT_MIN_EVIDENCE,
                                "artifact_max": config.ARTIFACT_MAX},
            },
            "total_usd_month": round(sum(p["calc"]["usd_month"] for p in ranked), 2),
            "total_hours_month": round(sum(p["calc"]["hours_month"] for p in ranked), 2),
            "opportunities": ranked,
            "held_back": [p for p in processes if not p["ships"]],
        }
        config.DATA.write_text(json.dumps(data, indent=1), encoding="utf-8")
        write_report(data)
        res = {"opportunities": len(ranked), "total_usd_month": data["total_usd_month"],
               "artifacts": artifacts, "artifact_failures": [p["id"] for p in processes
                                                             if p.get("artifact") and "error" in p["artifact"]]}
    log("finalize", seconds=t.seconds, **res)
    return res


def prepare_summary() -> dict:
    msgs = load_messages()
    dups = [m for m in msgs if m["dup_of"]]
    return {
        "files": len(msgs), "canonical": len(msgs) - len(dups), "duplicates": len(dups),
        "duplicate_pairs": [{"id": m["id"], "dup_of": m["dup_of"], "why": m["dup_reason"]} for m in dups],
        "date_status": dict(Counter(m["date_status"] for m in msgs)),
        "date_problems": [{"id": m["id"], "status": m["date_status"], "raw": m["date_raw"]}
                          for m in msgs if m["date_status"] != "ok"],
        "mailboxes": dict(Counter(m["mailbox"] for m in msgs)),
        "largest": max(msgs, key=lambda m: m["bytes"])["id"],
        "shards": len(_shard_metas()),
        "business_messages": _business_count(),
        "quarantined": [{"id": k, "signals": v} for k, v in quarantined_ids().items()],
    }


def _business_count() -> int:
    n = 0
    for p in config.EXTRACT.glob("*.json"):
        try:
            n += sum(1 for r in json.loads(p.read_text())["messages"] if r.get("business"))
        except Exception:
            pass
    return n

"""CLI for the deterministic side of the observation agent.

  python3 -m obs prepare        parse + dedupe + shard; list shards still needing extraction
  python3 -m obs labels         validate all extractions, build the activity-label list for clustering
  python3 -m obs estimate       validate taxonomy, compute processes/hours/dollars, list artifact jobs
  python3 -m obs finalize       validate artifacts, write out/data.json and out/report.md
  python3 -m obs status         one-line view of what is done and what is pending
  python3 -m obs verify [-n N]  re-check N random shipped citations against the raw files
  python3 -m obs serve          dashboard on http://localhost:8765
  python3 -m obs hook           PostToolUse hook: validates whatever file a subagent just wrote
  python3 -m obs check PATH     same validation for one file, run by hand or by a subagent
  python3 -m obs log STEP k=v   append a line to out/run_log.jsonl (used by the orchestrator)
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

from . import config


def _print(obj):
    print(json.dumps(obj, indent=1))


def cmd_hook() -> int:
    """Claude Code PostToolUse hook. Exit 2 sends stderr back to the agent that wrote the file."""
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    fp = (event.get("tool_input") or {}).get("file_path") or ""
    return check_path(fp)


def check_path(fp: str) -> int:
    """Validate one written file (extraction, taxonomy or artifact). Same logic as the hook, callable directly."""
    if not fp:
        return 0
    path = Path(fp)
    if not path.is_absolute():
        path = config.ROOT / path
    path = path.resolve()
    try:
        rel = path.relative_to(config.ROOT).as_posix()
    except ValueError:
        return 0
    if not path.exists():
        print(f"VALIDATION FAILED: {rel} does not exist", file=sys.stderr)
        return 2
    from .citations import load_and_validate, validate_artifact_text
    from .pipeline import validate_taxonomy
    errors: list[str] = []
    if rel.startswith("work/extract/") and rel.endswith(".json"):
        _, fatal, dropped = load_and_validate(path)
        errors = fatal + [f"{w}: {y}" for w, y in dropped]
    elif rel == "work/taxonomy.json":
        _, errors = validate_taxonomy()
    elif rel.startswith("out/artifacts/") and rel.endswith(".md"):
        text = path.read_text(encoding="utf-8")
        _, errors = validate_artifact_text(text)
        first = text.splitlines()[0] if text else ""
        if "job=" not in first:
            errors.append("first line must be the HTML comment <!-- job=JOB_HASH --> copied from the job file")
    else:
        return 0
    if errors:
        print(f"VALIDATION FAILED for {rel} ({len(errors)} problem(s)). Fix these and rewrite the file:", file=sys.stderr)
        for e in errors[:40]:
            print(" - " + e, file=sys.stderr)
        if len(errors) > 40:
            print(f" - ... and {len(errors) - 40} more", file=sys.stderr)
        return 2
    return 0


def cmd_status():
    from .citations import load_and_validate
    from .pipeline import _shard_metas, validate_taxonomy
    metas = _shard_metas()
    done = sum(1 for m in metas if (config.EXTRACT / f"{m['name']}.json").exists()
               and not load_and_validate(config.EXTRACT / f"{m['name']}.json")[1])
    tax_ok, _ = validate_taxonomy() if config.LABELS.exists() else (False, [])
    arts = sorted(p.name for p in config.ARTIFACTS.glob("*.md")) if config.ARTIFACTS.exists() else []
    _print({"shards_done": done, "shards_total": len(metas), "taxonomy_valid": tax_ok,
            "artifacts": arts, "data_json": config.DATA.exists()})


def cmd_verify(n: int, seed: int | None):
    """Pull random shipped claims and check each quote against the raw file, like a reviewer would."""
    from .citations import CITE_RE, quote_in_message
    data = json.loads(config.DATA.read_text())
    claims = [(p["id"], e["msg"], e["quote"]) for p in data["opportunities"] for e in p["evidence"]]
    for a in config.ARTIFACTS.glob("*.md"):
        claims += [(a.stem + " (artifact)", mid, q) for mid, q in CITE_RE.findall(a.read_text(encoding="utf-8"))]
    rng = random.Random(seed)
    sample = rng.sample(claims, min(n, len(claims)))
    bad = 0
    for pid, mid, q in sample:
        ok = quote_in_message(mid, q)
        bad += not ok
        print(f"{'OK ' if ok else 'BAD'}  {pid:<16} corpus/{mid:<34} \"{q[:70]}\"")
    print(f"\n{len(sample) - bad}/{len(sample)} sampled claims verified verbatim against raw files "
          f"(population: {len(claims)} claims)")
    return 1 if bad else 0


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    from . import pipeline
    if cmd == "prepare":
        _print(pipeline.prepare(force="--force" in rest))
    elif cmd == "labels":
        res = pipeline.labels()
        _print(res)
        return 0 if res.get("ready") else 1
    elif cmd == "estimate":
        res = pipeline.build()
        _print(res)
        return 0 if res.get("ready") else 1
    elif cmd == "finalize":
        _print(pipeline.finalize())
    elif cmd == "status":
        cmd_status()
    elif cmd == "verify":
        n = int(rest[rest.index("-n") + 1]) if "-n" in rest else 30
        seed = int(rest[rest.index("--seed") + 1]) if "--seed" in rest else None
        return cmd_verify(n, seed)
    elif cmd == "hook":
        return cmd_hook()
    elif cmd == "check":
        rc = check_path(rest[0] if rest else "")
        if rc == 0:
            print(f"OK {rest[0] if rest else ''}")
        return rc
    elif cmd == "log":
        from .runlog import log
        fields = dict(kv.split("=", 1) for kv in rest[1:] if "=" in kv)
        _print(log(rest[0] if rest else "note", **fields))
    elif cmd == "serve":
        from .server import serve
        port = int(rest[rest.index("--port") + 1]) if "--port" in rest else 8765
        serve(port)
    else:
        print(f"unknown command {cmd!r}\n{__doc__}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Localhost dashboard server. Standard library only, read-only, no model involvement."""
from __future__ import annotations

import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import config
from .citations import CITE_RE
from .parse import read_raw

DASHBOARD = config.ROOT / "dashboard" / "index.html"


class Store:
    """Loads run output once per request batch; cheap enough to reload on change."""

    def __init__(self, root: Path = config.ROOT):
        self.root = root
        self._mtime = None
        self.reload()

    def reload(self):
        data_p = self.root / "out" / "data.json"
        mt = data_p.stat().st_mtime if data_p.exists() else None
        if mt == self._mtime and hasattr(self, "data"):
            return
        self._mtime = mt
        self.data = json.loads(data_p.read_text()) if data_p.exists() else None
        self.messages = {}
        msgs_p = self.root / "work" / "messages.jsonl"
        if msgs_p.exists():
            for line in msgs_p.open(encoding="utf-8"):
                m = json.loads(line)
                m.pop("body", None)
                self.messages[m["id"]] = m
        self.cited_by: dict[str, list[dict]] = {}
        if self.data:
            for p in self.data["opportunities"] + self.data.get("held_back", []):
                for e in p["evidence"]:
                    self.cited_by.setdefault(e["msg"], []).append(
                        {"where": p["id"], "name": p["name"], "quote": e["quote"], "signal": e["signal"]})
        art_dir = self.root / "out" / "artifacts"
        if art_dir.exists():
            for a in sorted(art_dir.glob("*.md")):
                for mid, q in CITE_RE.findall(a.read_text(encoding="utf-8")):
                    self.cited_by.setdefault(mid, []).append(
                        {"where": a.stem, "name": f"Artifact {a.stem}", "quote": q, "signal": "artifact"})

    def message(self, mid: str):
        if mid not in self.messages:   # whitelist: only ids the parser produced, so no path traversal
            return None
        meta = self.messages[mid]
        dups = [m["id"] for m in self.messages.values() if m.get("dup_of") == mid]
        return {"meta": meta, "raw": read_raw(self.root / "corpus" / mid), "duplicates": dups,
                "cited_by": self.cited_by.get(mid, [])}

    def artifact(self, pid: str):
        if not re.fullmatch(r"P\d{2}", pid or ""):
            return None
        p = self.root / "out" / "artifacts" / f"{pid}.md"
        return {"id": pid, "markdown": p.read_text(encoding="utf-8")} if p.exists() else None

    def runlog(self):
        p = self.root / "out" / "run_log.jsonl"
        return [json.loads(l) for l in p.open()] if p.exists() else []


def make_handler(store: Store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj, code=200):
            self._send(code, json.dumps(obj).encode(), "application/json; charset=utf-8")

        def do_GET(self):
            store.reload()
            u = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            if u.path in ("/", "/index.html"):
                return self._send(200, DASHBOARD.read_bytes(), "text/html; charset=utf-8")
            if u.path == "/api/data":
                return self._json(store.data) if store.data else self._json({"error": "no run output yet"}, 404)
            if u.path == "/api/message":
                m = store.message(q.get("id", ""))
                return self._json(m) if m else self._json({"error": "unknown message id"}, 404)
            if u.path == "/api/artifact":
                a = store.artifact(q.get("id", ""))
                return self._json(a) if a else self._json({"error": "unknown artifact"}, 404)
            if u.path == "/api/runlog":
                return self._json(store.runlog())
            return self._json({"error": "not found"}, 404)

    return Handler


def serve(port: int = 8765, root: Path = config.ROOT):
    httpd = ThreadingHTTPServer(("127.0.0.1", port), make_handler(Store(root)))
    print(f"Dashboard: http://localhost:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass

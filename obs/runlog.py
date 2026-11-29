import json
import time
from datetime import datetime, timezone

from . import config


def log(step: str, **fields) -> dict:
    config.OUT.mkdir(parents=True, exist_ok=True)
    rec = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "step": step, **fields}
    with config.RUN_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
    return rec


class Timer:
    def __enter__(self):
        self.t0 = time.time()
        return self

    def __exit__(self, *a):
        self.seconds = round(time.time() - self.t0, 2)

"""Background job worker for investigations and training."""

from __future__ import annotations
import threading
import time
import uuid
from typing import Dict

from .store import Store

class Worker:
    def __init__(self, store: Store):
        self.store = store
        self._active = 0
        self._lock = threading.Lock()

    def active_count(self) -> int:
        with self._lock:
            return self._active

    def submit(self, req) -> str:
        run_id = str(uuid.uuid4())[:12]
        record = {
            "id": run_id,
            "status": "queued",
            "created": time.time(),
            "request": req.dict() if hasattr(req, "dict") else req,
            "events": [],
        }
        self.store.put_run(run_id, record)
        t = threading.Thread(target=self._run, args=(run_id, req), daemon=True)
        t.start()
        return run_id

    def _run(self, run_id: str, req):
        with self._lock:
            self._active += 1
        try:
            # Simplified execution path
            record = self.store.get_run(run_id)
            record["status"] = "running"
            self.store.put_run(run_id, record)
            time.sleep(0.1)  # placeholder for real work
            record["status"] = "completed"
            record["events"].append({"seq": 1, "type": "done"})
            self.store.put_run(run_id, record)
        finally:
            with self._lock:
                self._active -= 1

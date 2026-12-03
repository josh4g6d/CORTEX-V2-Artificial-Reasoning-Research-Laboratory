"""FastAPI application for the local CORTEX workstation."""

from __future__ import annotations
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from .store import Store
from .worker import Worker
from .contracts import RunRequest, StatusResponse

def create_app(data_dir: Optional[Path] = None) -> FastAPI:
    app = FastAPI(title="CORTEX", version="2.0.0")
    store = Store(data_dir or Path.home() / "CORTEX-data")
    worker = Worker(store)

    @app.get("/api/status")
    def status():
        return {"version": "2.0.0", "status": "ok", "jobs": worker.active_count()}

    @app.get("/api/questions")
    def questions():
        from cortex.tasks.bank import list_questions
        return list_questions()

    @app.post("/api/runs")
    def start_run(req: RunRequest):
        run_id = worker.submit(req)
        return {"run_id": run_id}

    @app.get("/api/runs/{run_id}")
    def get_run(run_id: str):
        record = store.get_run(run_id)
        if not record:
            raise HTTPException(404, "run not found")
        return record

    # Serve frontend
    frontend = Path(__file__).resolve().parents[2] / "frontend"
    if frontend.exists():
        app.mount("/", StaticFiles(directory=str(frontend), html=True), name="frontend")

    return app

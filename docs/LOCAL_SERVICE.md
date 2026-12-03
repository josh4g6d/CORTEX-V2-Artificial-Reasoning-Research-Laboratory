# Local Service

## Starting

```powershell
.\scripts\setup.ps1
.\scripts\start.ps1
```

Or:

```bash
python -m cortex serve --port 8740
```

## API surface

- `GET /api/status`
- `GET /api/questions`
- `POST /api/runs`
- `GET /api/runs/{id}`

The browser UI is served from the same origin. All state is stored under the configured data directory (default `~/CORTEX-data`).

# AegisRun

Agentic Runtime Security & Governance Platform.

## Current scope

The initial gateway provides:

- `GET /health` — liveness probe
- `GET /ready` — readiness probe
- `GET /version` — deployment identity

Next: DataShield policy evaluation with audit-ready evidence.

## Local development

```bash
uv sync
uv run ruff check .
uv run pytest
uv run uvicorn apps.gateway.aegisrun_gateway.main:app --host 127.0.0.1 --port 8000
```

"""FastAPI entry point for the AegisRun control-plane gateway."""

from fastapi import FastAPI

from apps.gateway.aegisrun_gateway.config import get_settings


def create_app() -> FastAPI:
    """Builds the application so tests can create isolated instances."""
    settings = get_settings()

    app = FastAPI(
        title="AegisRun Gateway",
        version=settings.version,
        description="Agentic Runtime Security & Governance Platform",
    )

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        """Liveness check: confirms that the process is running."""
        return {"status": "ok", "service": settings.service_name}

    @app.get("/ready", tags=["system"])
    def ready() -> dict[str, str]:
        """Readiness check: future versions will verify dependencies here."""
        return {"status": "ready"}

    @app.get("/version", tags=["system"])
    def version() -> dict[str, str]:
        """Returns deployment identity without exposing sensitive config."""
        return {
            "service": settings.service_name,
            "environment": settings.environment,
            "version": settings.version,
        }

    return app


app = create_app()

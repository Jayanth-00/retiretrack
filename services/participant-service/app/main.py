from fastapi import FastAPI

from app.config import settings
from app.routers import participants

app = FastAPI(
    title="Participant Service",
    description="Participant profiles, plan enrollment, and beneficiaries.",
    version="0.1.0",
)

app.include_router(participants.router)


@app.get("/health")
def health():
    """Kubernetes will poll this for liveness/readiness checks starting
    Phase 6 — keep it dependency-free so it can't false-negative because
    of a slow database, only because the process itself is dead."""
    return {"status": "ok", "service": settings.service_name, "environment": settings.environment}

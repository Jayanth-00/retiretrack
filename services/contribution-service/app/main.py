from fastapi import FastAPI

from app.routers import contributions

app = FastAPI(title="RetireTrack Contribution Service")

app.include_router(contributions.router)


@app.get("/health")
def health():
    # Intentionally dependency-free - K8s liveness/readiness probes should not
    # depend on the database being reachable.
    return {"status": "ok"}

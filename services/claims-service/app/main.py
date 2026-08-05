from fastapi import FastAPI

from app.routers import claims

app = FastAPI(title="RetireTrack Claims Service")

app.include_router(claims.router)


@app.get("/health")
def health():
    # Dependency-free on purpose - K8s probes should not fail when the DB blips
    return {"status": "ok"}

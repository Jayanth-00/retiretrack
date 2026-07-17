# participant-service

Participant profiles, plan enrollment, and beneficiaries. Other services
call this one for participant identity — see ADR-0002.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | `/participants` | Enroll a participant |
| GET | `/participants` | List participants |
| GET | `/participants/{id}` | Get one participant |
| POST | `/participants/{id}/beneficiaries` | Add a beneficiary |
| GET | `/health` | Health check (used by K8s probes from Phase 6 onward) |

## Run it locally (Windows / PowerShell)

**1. Start a local Postgres** (quick way, using Docker just for local dev —
this is separate from the service's own Dockerfile, which comes in Phase 2):
```powershell
docker run --name retiretrack-postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=participant_db -p 5432:5432 -d postgres:16
```

**2. Create a virtual environment and install dependencies**
```powershell
cd services\participant-service
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**3. Set up your local env file**
```powershell
Copy-Item .env.example .env
```
The defaults in `.env.example` already match the Docker Postgres command above.

**4. Run the first migration**
```powershell
alembic revision --autogenerate -m "create participants and beneficiaries tables"
alembic upgrade head
```

**5. Start the service**
```powershell
uvicorn app.main:app --reload
```

**6. Try it**
Open http://127.0.0.1:8000/docs — FastAPI's interactive Swagger UI. Try
`POST /participants` first (you need a participant before you can add a
beneficiary to one).

# ADR-0003: Database-per-Service

## Context
With three services, the tempting shortcut is one shared Postgres database
with three schemas, queried directly across service boundaries when convenient.
That shortcut is exactly what turns "microservices" into a distributed
monolith — you get all the deployment complexity of microservices with none
of the independence benefits, because a schema change in one service can
silently break another.

## Decision
Each service gets **its own Postgres database** (own schema, own connection
string, own Alembic migration history). Redis is shared as a cache layer only —
never as a system of record — since cached data is disposable by definition.
Services never query another service's database directly; if
contribution-service needs participant data, it calls participant-service's
API.

## Consequences
- Real service independence: participant-service can change its schema
  without coordinating a release with the other two
- Cost of this: no cheap SQL JOINs across service data. Any "give me
  participant + their contribution history" view has to be composed at the
  API or frontend layer, or via an aggregation endpoint later if needed
- Three separate databases to provision, back up, and migrate — more
  Terraform and more Helm values, but this is exactly the operational
  reality the project is meant to demonstrate
- This is the connecting piece to the "learn SQL/structured data" gap
  identified from job description analysis on the RAG project — real
  hands-on schema design and migrations, not just query-writing

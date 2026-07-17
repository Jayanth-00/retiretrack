# ADR-0002: Service Boundaries

## Context
Retirement plan participant portals (like Voya's) center on three distinct
areas of work: who the participant is, how their money is allocated, and how
claims get processed. These have different data, different change frequency,
and different consumers — the classic signal that they should be separate
services rather than modules in one app.

## Decision
Three services, split by business capability, not by technical layer:

- **participant-service** — identity, plan enrollment, beneficiaries.
  Changes rarely. Every other service depends on it for participant identity.
- **contribution-service** — contribution rate, fund allocation, projected
  retirement income. Changes often (this is where the interesting business
  logic lives — the myOrangeMoney-style projection calculation).
- **claims-service** — HSA/FSA-style claim submission and status. Mostly
  independent workflow; doesn't need to know about investment allocation.

## Consequences
- Each service owns its own data — no service reaches into another's database
  (see ADR-0003)
- participant-service becomes a dependency for the other two (for participant
  ID lookups) — this is intentional and mirrors how identity/profile services
  work in real systems, but it means participant-service's uptime matters more
  than the others'. Worth calling out explicitly rather than discovering it
  later.
- Three services is small enough to build and operate solo, large enough to
  demonstrate real inter-service communication, shared auth, and independent
  deployability — the things interviewers actually ask about

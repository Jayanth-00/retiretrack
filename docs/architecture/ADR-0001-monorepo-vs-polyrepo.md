# ADR-0001: Monorepo vs Polyrepo

## Context
We have three backend microservices and a frontend. Real orgs split on this —
Voya-scale platforms typically run polyrepo (one repo per deployable, independent
versioning, independent access control). A portfolio project has different
constraints: one contributor, need for fast iteration, and a strong desire for
CI/CD examples to be easy to review in one place.

## Decision
Use a **monorepo**: `services/`, `frontend/`, and `infra/` all live in one
GitHub repository. CI uses path filters so a change to `contribution-service/`
only triggers that service's pipeline, not all three.

## Consequences
- Easier to review end-to-end (one PR can touch a service and its Helm chart together)
- Path-filtered GitHub Actions workflows are required from day one, or every
  commit rebuilds everything — this is itself a useful thing to demonstrate
- Each service still gets its own Dockerfile, its own Helm chart, and its own
  independently versioned image tag — the deployability boundary is unchanged
  even though the source boundary is shared
- If this were a real multi-team org, the recommendation would flip to polyrepo
  once team ownership boundaries hardened. Worth stating out loud in interviews:
  this is a deliberate portfolio-scale tradeoff, not a claim that monorepo is
  always correct.

# ADR-0004: Environment Strategy

## Context
Mirroring the environment naming used at Voya (unit / intg / accp / prod)
rather than the generic dev/staging/prod naming — this is a deliberate choice
to make the project's promotion workflow map directly onto real enterprise
practice.

## Decision
Four environments, one AKS namespace each, promoted in sequence:

| Env | Purpose | Trigger | Gate |
|---|---|---|---|
| unit | Fast feedback — unit tests, SonarQube, Snyk | every PR | none |
| intg | Services integrated together, shared test DB | merge to main | none |
| accp | Production-like config, final acceptance check | after intg passes | manual approval |
| prod | Live | after accp passes | manual approval |

Each environment gets its own Helm values file (`values-unit.yaml`,
`values-intg.yaml`, etc.) controlling replica count, resource limits, and
which database connection string to use. Azure DevOps Environments model the
approval gates on accp and prod.

## Consequences
- Namespaces, not separate clusters — cheaper and simpler for a solo project.
  Documented tradeoff: real orgs (including Voya's likely setup) often isolate
  prod into its own cluster or subscription for blast-radius containment;
  namespace isolation is a portfolio-scale simplification, not the claim that
  it's sufficient at real scale
- Every environment needs its own set of secrets in Key Vault — this gets
  built out in Phase 3, not deferred
- A change has to pass through 3 gates (intg auto, accp manual, prod manual)
  before reaching users — this is the thing to point at when asked "how do
  you prevent bad deploys?"

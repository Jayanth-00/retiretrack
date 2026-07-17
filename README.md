# RetireTrack

A retirement plan participant portal, built as an end-to-end DevOps portfolio project.
The application itself is intentionally simple — the point of this repo is the
**path code takes from a developer's laptop to a running, monitored production system**.

## What this is

Three backend microservices + a React frontend, modeling the core workflows of a
workplace retirement plan:

- **participant-service** — participant profiles, plan enrollment, beneficiaries
- **contribution-service** — contribution rate changes, fund allocation, retirement income projection
- **claims-service** — HSA/FSA-style claim submission and status tracking
- **frontend** — React dashboard consuming the three services

## What this demonstrates

- CI: GitHub Actions (build, test, static analysis, dependency/image scanning)
- Artifact management: JFrog Artifactory
- CD: Azure DevOps release pipelines with environment-gated promotion
- Infrastructure as Code: Terraform (AKS, networking, container registry, Key Vault)
- Orchestration: Kubernetes (AKS) via Helm, one values file per environment
- Environments: unit → intg → accp → prod
- Observability: Prometheus, Grafana, centralized logging, basic tracing
- Security: SonarQube (code quality), Snyk (dependency + image scanning), Key Vault (secrets), RBAC + NetworkPolicies (cluster)

## Repo layout

See `docs/architecture/` for the reasoning behind every structural decision (ADRs).
Short version:

```
retiretrack/
├── docs/architecture/     # ADRs — the "why" behind every decision below
├── services/              # backend microservices, one folder each
├── frontend/               # React app
├── infra/terraform/        # cluster + cloud infra as code
├── infra/helm/             # one Helm chart per deployable, per-env values
├── .github/workflows/      # CI (GitHub Actions)
└── azure-pipelines/        # CD (Azure DevOps release pipelines)
```

## Status

Phase 0: architecture + repo scaffold. No application code yet — that's Phase 1.

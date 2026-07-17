# ADR-0005: Split CI (GitHub Actions) from CD (Azure DevOps)

## Context
Source lives on GitHub. The natural default would be GitHub Actions end to
end, including deployment. Splitting CI and CD across two tools looks
redundant at first glance — it isn't, and it's worth documenting why.

## Decision
- **GitHub Actions** owns CI only: build, unit test, SonarQube scan, Snyk
  scan, image build, push to JFrog Artifactory. Triggered by PRs and merges.
- **Azure DevOps** owns CD only: pulls the approved image from Artifactory,
  runs the Helm-based release through unit → intg → accp → prod, using Azure
  DevOps Environments for approval gates.

## Consequences
- Mirrors a genuinely common enterprise pattern: source and fast feedback in
  GitHub, governed release process in Azure DevOps — particularly common
  where Azure DevOps is already the org's release-management standard, as it
  is in many Microsoft-shop enterprises
- Requires a real handoff artifact between the two systems: the image tag in
  JFrog Artifactory is the contract. Azure DevOps doesn't rebuild anything —
  it deploys exactly what CI already tested and scanned. This "build once,
  promote everywhere" principle is deliberately the point being demonstrated
- Two systems to configure and keep in sync (service connections, credentials
  for Artifactory in both tools) — more setup cost than a single-tool
  pipeline, but this cost is itself realistic: most engineers will work across
  a similar split at some point
- If this project needs to be simplified later for time, the fallback is
  GitHub Actions end-to-end with environment protection rules — documented
  here so that's a conscious regression, not a forgotten shortcut

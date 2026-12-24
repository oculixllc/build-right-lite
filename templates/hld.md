# High-level design: <system>
**Status:** draft · **Owner:** · **Date:** · **Related ADRs:**

## 1. Goals, non-goals, users
## 2. Requirements
Functional · non-functional (availability, latency, throughput, data retention) - label assumptions.
## 3. Architecture overview
```mermaid
flowchart LR
  user[User] --> edge[Edge / LB] --> svc[Service] --> db[(Data store)]
  svc --> ext[External API]
```
Components, responsibilities, data flows, trust boundaries.
## 4. Data
Classification, storage, encryption, retention, backup, residency.
## 5. Security and identity
Identities, roles (link IAM review), network, secrets, audit logging, threat model link.
## 6. Reliability
SLOs, failure modes and mitigations, scaling, DR (RTO/RPO).
## 7. Operations
Deploy, observability, runbooks, on-call.
## 8. Cost
Drivers, estimate with assumptions, guardrails.
## 9. Pillar review
| Pillar | Score 1-5 | Confidence | Evidence / gaps |
|---|---|---|---|
| Operational excellence | | | |
| Security, privacy, compliance | | | |
| Reliability | | | |
| Cost optimization | | | |
| Performance optimization | | | |
| Sustainability | | | |
## 10. Open questions and risks

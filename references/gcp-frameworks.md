# Google Cloud reference frameworks (shared by plan-audit, career-coach, job-bible, build-right)

Use these as the grading lens whenever work targets Google Cloud. They are updated over time: cite pillar or control names only as pointers and tell the user to **verify specifics against current Google documentation**, not memory.

- **Google Cloud Well-Architected Framework** (formerly the Architecture Framework). Verified 2026-12-12: six pillars - Operational Excellence · Security, Privacy and Compliance · Reliability · Cost Optimization · Performance Optimization · Sustainability - plus cross-pillar perspectives such as AI and ML. Source: https://docs.cloud.google.com/architecture/framework (one Google page still lists fewer pillars, so confirm on the current page).
- **Secure AI Framework (SAIF)** - six core elements: security foundations · detection and response · automated defenses · platform-level controls · adaptive controls · contextualized risk. Elements are not meant to be applied in order. Source: https://safety.google/cybersecurity-advancements/saif
- **Google Cloud security best practices catalog** - IAM, networking, data protection, logging.
- **FinOps Foundation practice** - labeling, billing export to BigQuery, budgets and alerts, committed-use discounts, rightsizing, showback/chargeback.

Typical checks: landing zone and org-policy governance, identity (Workload Identity Federation), network topology (hub-and-spoke, Shared VPC), observability (Logging, Monitoring, Trace), DR testing, cost guardrails.

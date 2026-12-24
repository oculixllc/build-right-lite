---
name: build-right-lite
description: Free edition. Design a small Google Cloud system on paper (one high-level design plus one decision record) and run an offline security scan of an existing Terraform or policy repo for IAM, network and secret problems. Read-only and never applies anything. The full edition adds the gated workflow, free-tier cost profile, observability, FinOps, CI, tests, runbooks and a pillar scorecard. Command - /build-right-lite
argument-hint: "[design|review] [repo path or goal]"
---

# Build Right (free edition)

Two modes only. Both are read-only: never run `terraform apply`, never change a cloud account, never ask for credentials.

## Invocation
Run as `/build-right-lite <mode> [details]`. Modes: `design`, `review`.
1. First word of the arguments is the mode; the rest is context (a goal, or a repo path).
2. Otherwise infer from the request; if still unclear, ask one question listing the two modes.
3. State the mode in one line before starting.

## Rules
- Only claim what you verified. Never invent limits, prices or framework text; say "verify" and name the Google page to check. Pillar names are in `references/gcp-frameworks.md`.
- Least privilege by default (`references/least-privilege.md`). No secrets in output.
- Findings are candidates for human review, not proof. A scanner finds patterns, not business logic.
- No compliance or certification claims.

## Mode `design`
1. Ask only what is missing: what the system does, who uses it, data it holds, expected scale, cloud (default Google Cloud).
2. Produce **one high-level design** from `templates/hld.md` and **one decision record** from `templates/adr.md` for the single most important choice.
3. End with a short check against the six Well-Architected pillars: one line per pillar, marked covered or not assessed.
4. Not in this edition: cost profiles, observability and FinOps plans, threat model, test plan, runbooks, CI and Terraform modules.

## Mode `review`
1. Confirm the path. Locate `<SKILL_DIR>` as this skill installation directory.
Run `python3 <SKILL_DIR>/scripts/scan_iac_lite.py <path>` (add `--json` for machine output). Fixture and vendor folders are skipped by default.
2. Present findings by severity in a table: rule, location, problem, one-line fix. Do not invent findings the scanner did not report.
3. Read the IAM and network files yourself against `references/least-privilege.md` and add any clear issue the scanner cannot see, labelled "manual read".
4. If a finding is intentional, say how to record it: `# scan:ignore RULE reason`.
5. Not in this edition: container, CI, database and cost rules, corrected Terraform, and the pillar scorecard.

<!-- upgrade:start -->
## About this edition
This is the free edition of **build-right** by Oculix. It covers only the scope above. Not included: the gated plan-design-secure-build-verify-ship-run workflow, an always-free-tier cost profile and cost rules, observability and FinOps plans, CI templates, Terraform modules, test plans, runbooks, a Gantt and Jira export, diagrams, a pillar scorecard and corrected Terraform.
<!-- upgrade:end -->

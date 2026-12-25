---
name: build-right-lite
description: Free edition. Design a small Google Cloud system on paper (one high-level design plus one decision record) and run an offline security scan of an existing Terraform or policy repo for IAM, network and secret problems. Read-only and never applies anything. Command - /build-right-lite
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
1. Confirm the target directory or files to inspect (Terraform, IAM policies, Dockerfiles, or GitHub Actions workflows).
2. Audit the files against the rules in `references/scan-rules.md` and `references/least-privilege.md`.
3. Present findings by severity in a table: rule ID, location, problem, one-line fix.
4. If a finding is intentional, record it as `# scan:ignore RULE reason`.

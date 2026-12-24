# Build Right (Lite Edition)

> Offline Google Cloud architecture and IaC security scanner for AI coding agents (Claude Code, Gemini CLI, Cursor, Antigravity).

[![Skills CLI](https://img.shields.io/badge/skills-installable-blue)](https://skills.sh)
[![License](https://img.shields.io/badge/license-Oculix%20Free-green)](LICENSE.md)

**Build Right Lite** produces high-level Google Cloud architecture designs (HLD + ADR) and runs an offline security review on your Terraform or policy repositories for IAM, network, and secret risks.

---

## Quickstart

Install directly into your AI coding agent via the Agent Skills CLI:

```bash
# Install globally for all agents (Claude Code, Gemini CLI, Cursor, Codex)
npx skills add oculixllc/build-right-lite -g -a '*'

# Or install globally for Claude Code specifically:
npx skills add oculixllc/build-right-lite -g -a claude-code

# Or install to current project only:
npx skills add oculixllc/build-right-lite
```

---

## How It Works

Invoke with your agent:

```text
/build-right-lite design "Event-driven document processing API"
```
or:
```text
/build-right-lite review ./infra/terraform
```

### Safety & Permissions Contract

- **100% Offline & Read-Only:** Never runs `terraform apply`, never mutates cloud state, and requires zero credentials or API keys.
- **Local & Private:** Code inspection executes locally on your machine with zero data exfiltration.

---

## Lite vs. Pro Edition

| Capability | Lite Edition (Free) | Pro Edition ($149) | Done-For-You Architecture ($495) |
| :--- | :---: | :---: | :---: |
| **High-Level Design (HLD)** | 1 Target Architecture | Full Multi-Tier Matrix | Full Multi-Tier Matrix |
| **Architecture Decision Record** | 1 Core Choice | Complete ADR Library | Certified Executive ADRs |
| **Offline IaC Security Scanner** | IAM, Network, Secrets | Full 24-Rule Engine | Full 24-Rule Engine |
| **Always-Free Tier Cost Profile** | ❌ | ✅ | ✅ |
| **Terraform Modules & CI/CD** | ❌ | ✅ | ✅ |
| **Observability & FinOps Runbooks** | ❌ | ✅ | ✅ |
| **Gantt & Jira Milestone Exporter** | ❌ | ✅ | ✅ |
| **Architect-Certified Review** | ❌ | ❌ | ✅ |

👉 **Upgrade to Pro or book an architecture review at [oculix.io/skills/build-right](https://oculix.io/skills/build-right/)**

---

## License

Copyright (c) 2026 Oculix LLC. Free for personal or internal business use. See [LICENSE.md](LICENSE.md).

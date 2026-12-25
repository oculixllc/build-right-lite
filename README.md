# Build Right (Lite Edition)

> Offline Google Cloud architecture and IaC security scanner for AI coding agents.

[![License](https://img.shields.io/badge/license-Oculix%20Free-green)](LICENSE.md)

**Build Right Lite** produces high-level Google Cloud architecture designs (HLD + ADR) and runs an offline security review on your Terraform or policy repositories for IAM, network, and secret risks.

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
| **High-Level Design (HLD)** | ✅ | ✅ | ✅ |
| **Architecture Decision Record (ADR)** | ✅ | ✅ | ✅ |
| **Offline IaC Least-Privilege Scan** | ✅ | ✅ | ✅ |
| **Well-Architected 6-Pillar Check** | ✅ | ✅ | ✅ |
| **End-to-End Gated Engineering Workflow** | ❌ | ✅ | ✅ |
| **Always-Free-Tier Cost Profiles** | ❌ | ✅ | ✅ |
| **Terraform Modules & CI Templates** | ❌ | ✅ | ✅ |
| **Architecture Diagrams & Jira Export** | ❌ | ✅ | ✅ |
| **Comprehensive Pillar Audit Scorecard** | ❌ | ✅ | ✅ |

Upgrade to Pro at [oculix.io/skills/build-right](https://oculix.io/skills/build-right/).

---

## License

Copyright (c) 2026 Oculix LLC. Free for personal or internal business use. See [LICENSE.md](LICENSE.md).


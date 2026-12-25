# Build Right Scan Rules (Free Edition)

Baseline security checks for Infrastructure as Code (Terraform), Dockerfiles, GitHub Actions workflows, and secrets.

| Rule ID | Severity | Scope | Pattern / Target | Problem | One-Line Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **IAM001** | HIGH | IaC | `roles/owner`, `roles/editor` | Primitive role grants overly broad access across the project. | Use a narrow predefined or custom role at the smallest scope. |
| **IAM002** | MED | IaC | `roles/viewer` | Primitive viewer role reads almost all project resources. | Grant specific read roles only on the necessary resources. |
| **IAM003** | HIGH | IaC | `allUsers`, `allAuthenticatedUsers` | Resource is open to the public or any authenticated Google account. | Remove public binding, or justify in an ADR and restrict by condition. |
| **IAM004** | HIGH | IaC | `google_service_account_key` | Long-lived service account key generated in source. | Use attached service accounts or Workload Identity Federation. |
| **IAM005** | HIGH | IaC | `Action = "*"` or `Action: ["*"]` | Wildcard action in IAM policy document. | List only the specific actions required. |
| **IAM006** | MED | IaC | `Resource = "*"` | Wildcard resource in IAM policy document. | Scope policy to specific resource ARNs, names, or paths. |
| **IAM007** | MED | IaC | `roles/iam.serviceAccountTokenCreator`, `serviceAccountUser`, `serviceAccountAdmin`, `securityAdmin` | Impersonation or IAM-admin role with privilege escalation risk. | Scope grant to a single service account and add an IAM condition. |
| **NET001** | HIGH | IaC | `0.0.0.0/0` in ingress CIDR / source ranges | Ingress port open to the entire public internet. | Restrict to known IP ranges, Cloud IAP, or an authenticated load balancer. |
| **NET002** | MED | IaC | `0.0.0.0/0` present | Open CIDR present; confirm if egress or intended edge. | Restrict destination or source CIDR where possible. |
| **STO001** | MED | IaC | `uniform_bucket_level_access = false` | Object-level ACLs enabled on Cloud Storage bucket. | Enable uniform bucket-level access (`true`). |
| **DB001** | MED | IaC | `deletion_protection = false` | Deletion protection disabled on database or stateful resource. | Enable deletion protection for production, or document the exception in an ADR. |
| **SEC001** | HIGH | Any | `AKIA[0-9A-Z]{16}` | AWS access key ID committed in source code. | Revoke, rotate, and move credential to Secret Manager. |
| **SEC002** | HIGH | Any | `-----BEGIN PRIVATE KEY-----` | Unencrypted private key committed in source code. | Revoke, rotate, and load private key from Secret Manager. |
| **SEC003** | HIGH | Any | `AIza[0-9A-Za-z_\-]{35}` | Google API key hardcoded in source code. | Restrict and rotate key; load at runtime from Secret Manager. |
| **SEC004** | MED | Any | Hardcoded password, token, or secret string | Possible hardcoded plaintext credential. | Reference a Secret Manager entry or environment variable instead. |
| **DOC001** | MED | Docker | `FROM <image>:latest` | Unpinned `:latest` base image in Dockerfile. | Pin to an immutable digest (`sha256:...`) or specific version tag. |
| **DOC002** | MED | Docker | `USER root` | Container explicitly configured to run as root. | Add and switch to a non-privileged user (`USER nonroot`). |
| **DOC003** | LOW | Docker | `ADD http://` or `ADD https://` | Remote `ADD` without integrity verification. | Use `COPY` of a verified artifact or `curl` with SHA256 checksum check. |
| **GHA001** | MED | CI/CD | `pull_request_target` trigger | `pull_request_target` runs with repo secrets on untrusted PR code. | Use `pull_request`, or never check out untrusted PR code in this workflow. |
| **GHA002** | MED | CI/CD | `uses: action@(main\|master\|latest)` | Action pinned to a mutable moving branch reference. | Pin action to a full immutable 40-character commit SHA. |
| **GHA003** | LOW | CI/CD | Action tag not pinned to commit SHA | Third-party GitHub Action not pinned to a commit SHA. | Pin to full commit SHA and configure Dependabot for version updates. |
| **GHA004** | MED | CI/CD | `permissions: write-all` | Workflow token granted blanket write permissions across repo. | Set minimal least-privilege per-job permissions. |

## Suppressions
To intentionally suppress a finding in IaC code, append or prepend an inline comment:
```hcl
# scan:ignore IAM001 Intentional break-glass owner role documented in ADR-002
```

# Least-privilege playbook

## Principles
1. **One identity per workload and environment.** Dedicated service account for each service, per environment; never the default compute account.
2. **Smallest role that works.** Prefer predefined narrow roles; use custom roles when a predefined role grants more than needed. **Never** primitive roles (Owner, Editor, Viewer) on workloads.
3. **Narrowest scope.** Grant at resource level (bucket, dataset, topic) before project, project before folder, folder before organization.
4. **No long-lived keys.** Use attached service accounts on Google-managed runtimes, Workload Identity Federation for CI and external workloads, short-lived tokens for humans. Disable key creation by org policy.
5. **Separate duties.** Deployer can deploy but not read data; runtime can read data but not change IAM; humans use groups, not direct grants.
6. **Conditions and expiry.** Use IAM conditions (time-bound, resource-name) for break-glass and temporary access.
7. **Prefer additive, per-member grants** in Terraform (`google_project_iam_member`) over authoritative bindings that can remove others' access, unless you intentionally manage the full set.
8. **Audit and shrink.** Review with IAM Recommender / policy analyzer findings and audit logs; remove unused grants on a schedule.
9. **Guardrails above the project:** org policies for domain restriction, public access prevention, uniform bucket access, disabling SA key creation, allowed regions.

## IAM review table (fill for every identity)
| Identity | Type | Purpose | Roles | Scope | Keys? | Condition | Justification | Reviewer / date |
|---|---|---|---|---|---|---|---|---|

Flag: primitive role, wildcard (`*`) actions or resources, `allUsers`/`allAuthenticatedUsers`, cross-project grants, impersonation (`iam.serviceAccountTokenCreator`, `serviceAccountUser`) beyond need, ability to modify IAM (`setIamPolicy`) outside the identity-admin role.

## CI/CD identity
GitHub Actions authenticates through Workload Identity Federation: restrict the provider with an attribute condition on repository (and branch or environment), grant the deploy service account only the roles needed for the resources it deploys, separate "plan" (read-only) from "apply" identities.

## Application level
Row/column-level security where data is multi-tenant · token scopes narrower than user rights · tool allowlists for AI agents · secrets read by the specific service account that needs them, not project-wide.

## AWS/Azure analogs
IAM roles with scoped policies and permission boundaries, OIDC for CI, no `*:*`; Azure managed identities, RBAC at narrowest scope, federated credentials. Same rules.

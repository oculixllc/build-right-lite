# Build-Right Security & Zero-Cost Policy

1. **Zero Billable Operations:** Always perform offline validation of Terraform files. Never invoke `terraform apply`, cloud-based scanners, or remote APIs that incur GCP cloud spend.
2. **Deterministic Output:** Follow SAIF and Google Cloud Well-Architected Framework guidelines without fabricating IAM roles or resource parameters.
3. **Local Scope:** All scan reports and architecture artifacts must remain on the user's local workstation.

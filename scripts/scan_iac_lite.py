#!/usr/bin/env python3
"""FREE EDITION: IAM, network and secret rules only (container, CI, database and cost rules are in the full edition).
Offline IaC and pipeline security baseline (stdlib only).

Fast, high-signal checks for least-privilege and secret hygiene in Terraform
and IAM policy JSON. It complements, not replaces,
tools such as checkov, trivy, tflint, gitleaks.

Usage:
    python scan_iac.py PATH [PATH ...] [--json] [--fail-on HIGH|MED|LOW|NONE]
Suppress a finding on the same or previous line:  # scan:ignore RULE_ID reason
Exit code 1 when a finding at or above --fail-on exists (default HIGH).
"""
import argparse, json, os, re, sys

SEV_ORDER = {"LOW": 1, "MED": 2, "HIGH": 3}
SKIP_DIRS = {".git", ".terraform", "node_modules", ".venv", "__pycache__", "dist"}
TF_EXT = {".tf", ".tfvars", ".json", ".yml", ".yaml", ".sh", ".env", ".py", ".js", ".ts"}

# (id, severity, applies_to, regex, message, fix)
RULES = [
    ("IAM001", "HIGH", "iac", r"roles/(owner|editor)\b",
     "Primitive role grants broad access.", "Use a narrow predefined or custom role at the smallest scope."),
    ("IAM002", "MED", "iac", r"roles/viewer\b",
     "Primitive viewer role reads most resources.", "Grant specific read roles on the needed resources."),
    ("IAM003", "HIGH", "iac", r"\b(allUsers|allAuthenticatedUsers)\b",
     "Resource is open to the public or any Google account.", "Remove, or justify in an ADR and restrict by condition."),
    ("IAM004", "HIGH", "iac", r"resource\s+\"google_service_account_key\"",
     "Long-lived service account key.", "Use attached service accounts or Workload Identity Federation."),
    ("IAM005", "HIGH", "iac", r"[\"']?Action[\"']?\s*[:=]\s*[\"']\*[\"']|[\"']?Action[\"']?\s*[:=]\s*\[\s*[\"']\*[\"']\s*\]",
     "Wildcard action in a policy.", "List only the actions required."),
    ("IAM006", "MED", "iac", r"[\"']?Resource[\"']?\s*[:=]\s*[\"']\*[\"']",
     "Wildcard resource in a policy.", "Scope to specific resource ARNs or names."),
    ("IAM007", "MED", "iac", r"roles/iam\.(serviceAccountTokenCreator|serviceAccountUser|serviceAccountAdmin|securityAdmin)\b",
     "Impersonation or IAM-admin role; verify it is necessary and narrowly scoped.", "Scope to a single service account; add a condition."),
    ("NET001", "HIGH", "iac", r"(source_ranges|cidr_blocks|cidr_ipv4|authorized_networks|ip_range|cidr_block)\b.*0\.0\.0\.0/0",
     "Ingress open to the internet.", "Restrict to known ranges, IAP, or a load balancer with auth."),
    ("NET002", "MED", "iac", r"0\.0\.0\.0/0",
     "Open CIDR present; confirm it is egress or an intended public edge.", "Restrict where possible."),
    ("STO001", "MED", "iac", r"uniform_bucket_level_access\s*=\s*false",
     "Object-level ACLs enabled.", "Enable uniform bucket-level access."),
    ("DB001", "MED", "iac", r"deletion_protection\s*=\s*false",
     "Deletion protection disabled.", "Enable for stateful production resources, or document the exception."),
    ("SEC001", "HIGH", "any", r"AKIA[0-9A-Z]{16}",
     "AWS access key ID in source.", "Revoke, rotate, move to a secret manager."),
    ("SEC002", "HIGH", "any", r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
     "Private key in source.", "Revoke, rotate, move to a secret manager."),
    ("SEC003", "HIGH", "any", r"AIza[0-9A-Za-z_\-]{35}",
     "Google API key in source.", "Restrict and rotate the key; load from a secret manager."),
    ("SEC004", "MED", "any", r"(?i)([\w\-]*(?:password|passwd|secret|token|api_?key)[\w\-]*)[\"']?\s*[:=]\s*[\"'][^\"'$\{\s]{8,}[\"']",
     "Possible hardcoded credential.", "Reference a secret manager entry instead."),
    ("DOC001", "MED", "docker", r"^\s*FROM\s+\S+:latest\b",
     "Unpinned :latest base image.", "Pin a digest or immutable tag."),
    ("DOC002", "MED", "docker", r"^\s*USER\s+root\b",
     "Container runs as root.", "Add a non-root USER."),
    ("DOC003", "LOW", "docker", r"^\s*ADD\s+https?://",
     "ADD from a URL.", "Use COPY of a verified artifact, or curl with checksum verification."),
    ("GHA001", "MED", "gha", r"\bpull_request_target\b",
     "pull_request_target runs with secrets; unsafe with untrusted code.", "Use pull_request, or never check out PR code in this trigger."),
    ("GHA002", "MED", "gha", r"uses:\s*\S+@(main|master|latest)\b",
     "Action pinned to a moving ref.", "Pin to a full commit SHA."),
    ("GHA003", "LOW", "gha", r"uses:\s*(?!\./)(?!docker://)\S+@(?![0-9a-f]{40}\b)\S+",
     "Action not pinned to a commit SHA.", "Pin to a full commit SHA and let Dependabot update it."),
    ("GHA004", "MED", "gha", r"permissions:\s*write-all",
     "Workflow token has write-all.", "Set minimal per-job permissions."),
]
# SEC004 noise control: keys that name a header/scope/count rather than hold a secret, and test code.
NON_SECRET_KEY = re.compile(r"(?i)(scopes?|header|names?|tokens$|budget|count|limit|path|url|type|prefix|format|endpoint)")
TEST_PATH = re.compile(r"(^|/)(tests?|__tests__|spec|testdata)(/|$)|(_test\.|\.test\.|\.spec\.)")
IGNORE_RE = re.compile(r"scan:ignore\s+([A-Z]+\d+)")


def kind(path):
    base = os.path.basename(path)
    if base.startswith("Dockerfile") or base.endswith(".dockerfile"):
        return "docker"
    if ".github" in path.replace("\\", "/").split("/") and path.endswith((".yml", ".yaml")):
        return "gha"
    return "iac"


def applies(rule_scope, k):
    if rule_scope == "any":
        return True
    if rule_scope == "iac":
        return k in ("iac", "gha")  # IaC rules also catch policy text in YAML
    return rule_scope == k


def iter_files(paths, include_fixtures):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and (include_fixtures or d != "fixtures")]
            for f in files:
                full = os.path.join(root, f)
                ext = os.path.splitext(f)[1]
                if ext in TF_EXT or f.startswith("Dockerfile") or f.endswith(".dockerfile") or f == ".env":
                    yield full


LITE_IDS = ['IAM001', 'IAM002', 'IAM003', 'IAM004', 'IAM005', 'IAM006', 'IAM007', 'NET001', 'NET002', 'STO001', 'SEC001', 'SEC002', 'SEC003', 'SEC004']
RULES = [r for r in RULES if r[0] in LITE_IDS]

def scan_file(path, profile="none"):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return []
    k = kind(path)
    code_ext = os.path.splitext(path)[1] in (".py", ".js", ".ts", ".sh", ".env")
    out = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(("#", "//")) and "scan:ignore" not in stripped and k != "docker":
            continue
        ignored = set(IGNORE_RE.findall(line)) | (set(IGNORE_RE.findall(lines[i - 1])) if i else set())
        for rid, sev, scope, rx, msg, fix in RULES:
            if code_ext and not rid.startswith("SEC"):
                continue
            if not applies(scope, k) or rid in ignored:
                continue
            m = re.search(rx, line)
            if m:
                if rid == "SEC004" and (NON_SECRET_KEY.search(m.group(1)) or TEST_PATH.search(path.replace("\\", "/"))):
                    continue
                out.append({"rule": rid, "severity": sev, "file": path, "line": i + 1,
                            "message": msg, "fix": fix, "excerpt": stripped[:140]})
    # NET002 is noise when NET001 already fired on the same line
    seen = {(f["file"], f["line"]) for f in out if f["rule"] == "NET001"}
    return [f for f in out if not (f["rule"] == "NET002" and (f["file"], f["line"]) in seen)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fail-on", default="HIGH", choices=["HIGH", "MED", "LOW", "NONE"])
    ap.add_argument("--include-fixtures", action="store_true", help="also scan directories named fixtures")
    a = ap.parse_args(argv)

    findings = []
    for f in iter_files(a.paths, a.include_fixtures):
        findings += scan_file(f)
    findings.sort(key=lambda x: (-SEV_ORDER[x["severity"]], x["file"], x["line"]))

    if a.json:
        print(json.dumps(findings, indent=2))
    else:
        counts = {s: sum(1 for x in findings if x["severity"] == s) for s in SEV_ORDER}
        print(f"IaC scan: {counts['HIGH']} HIGH, {counts['MED']} MED, {counts['LOW']} LOW\n")
        if findings:
            print("| Sev | Rule | Location | Issue | Fix |\n|---|---|---|---|---|")
            for x in findings:
                print(f"| {x['severity']} | {x['rule']} | {x['file']}:{x['line']} | {x['message']} | {x['fix']} |")
        else:
            print("No findings. This is a baseline only; run your full scanners too.")

    if a.fail_on != "NONE":
        thr = SEV_ORDER[a.fail_on]
        if any(SEV_ORDER[x["severity"]] >= thr for x in findings):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

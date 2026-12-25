#!/usr/bin/env python3
import json, os, shutil, subprocess, sys, tempfile, unittest

H = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(H, "scan_iac_lite.py")

BAD_TF = """resource "google_project_iam_member" "x" {
  project = "p"
  role    = "roles/editor"
  member  = "serviceAccount:a@p.iam.gserviceaccount.com"
}
resource "google_service_account_key" "k" {
  service_account_id = "abc"
}
resource "google_storage_bucket_iam_member" "pub" {
  bucket = "b"
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}
resource "google_compute_firewall" "ssh" {
  name = "ssh"
  source_ranges = ["0.0.0.0/0"]
}
resource "google_sql_database_instance" "db" {
  deletion_protection = false
}
locals {
  api_password = "fake-example-value-not-real"
  ok_ignored   = "roles/owner" # scan:ignore IAM001 break-glass, ADR-0007
}
"""

GOOD_TF = """resource "google_project_iam_member" "x" {
  project = "p"
  role    = "roles/run.invoker"
  member  = "serviceAccount:a@p.iam.gserviceaccount.com"
}
"""

BAD_POLICY = '{"Statement": [{"Effect": "Allow", "Action": "*", "Resource": "*"}]}'

def run(*a): return subprocess.run([sys.executable, "-I", T, *a], capture_output=True, text=True)

class Lite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmpdir = tempfile.mkdtemp(prefix="build_right_test_")
        cls.fixtures_dir = os.path.join(cls.tmpdir, "fixtures")
        os.makedirs(cls.fixtures_dir, exist_ok=True)
        with open(os.path.join(cls.fixtures_dir, "bad.tf"), "w") as f:
            f.write(BAD_TF)
        with open(os.path.join(cls.fixtures_dir, "good.tf"), "w") as f:
            f.write(GOOD_TF)
        with open(os.path.join(cls.fixtures_dir, "bad-policy.json"), "w") as f:
            f.write(BAD_POLICY)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmpdir, ignore_errors=True)

    def rules(self, p):
        return {f["rule"] for f in json.loads(run(p, "--json", "--fail-on", "NONE", "--include-fixtures").stdout)}

    def test_security_rules_fire(self):
        self.assertTrue({"IAM001", "IAM003", "IAM004", "NET001", "IAM005"} <= self.rules(self.fixtures_dir))

    def test_only_lite_rules(self):
        allowed = {"IAM001","IAM002","IAM003","IAM004","IAM005","IAM006","IAM007","NET001","NET002","STO001","SEC001","SEC002","SEC003","SEC004"}
        self.assertTrue(self.rules(self.fixtures_dir) <= allowed)

    def test_clean_file_exit_zero(self):
        self.assertEqual(run(os.path.join(self.fixtures_dir, "good.tf"), "--include-fixtures").returncode, 0)

    def test_no_cost_profile(self):
        self.assertNotEqual(run(self.fixtures_dir, "--profile", "free").returncode, 0)

if __name__ == "__main__":
    unittest.main()

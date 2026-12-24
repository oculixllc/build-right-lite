#!/usr/bin/env python3
import json, os, subprocess, sys, unittest
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, "scan_iac_lite.py"); F = os.path.join(os.path.dirname(H), "assets", "fixtures")
def run(*a): return subprocess.run([sys.executable, "-I", T, *a], capture_output=True, text=True)
class Lite(unittest.TestCase):
    def rules(self, p): return {f["rule"] for f in json.loads(run(p, "--json", "--fail-on", "NONE", "--include-fixtures").stdout)}
    def test_security_rules_fire(self):
        self.assertTrue({"IAM001", "IAM003", "IAM004", "NET001", "IAM005"} <= self.rules(F))
    def test_only_lite_rules(self):
        allowed = {"IAM001","IAM002","IAM003","IAM004","IAM005","IAM006","IAM007","NET001","NET002","STO001","SEC001","SEC002","SEC003","SEC004"}
        self.assertTrue(self.rules(F) <= allowed)
    def test_clean_file_exit_zero(self):
        self.assertEqual(run(os.path.join(F, "good.tf"), "--include-fixtures").returncode, 0)
    def test_no_cost_profile(self):
        self.assertNotEqual(run(F, "--profile", "free").returncode, 0)
if __name__ == "__main__": unittest.main()

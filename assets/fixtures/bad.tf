resource "google_project_iam_member" "x" {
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

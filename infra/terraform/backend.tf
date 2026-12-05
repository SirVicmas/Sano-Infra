terraform {
  backend "s3" {
    bucket       = "sano-assessment-storage-172680191596-172680191596-eu-west-1-an"
    key          = "task5/terraform.tfstate"
    region       = "eu-west-1"
    profile      = "kubeverse"
    encrypt      = true
    use_lockfile = true
  }
}

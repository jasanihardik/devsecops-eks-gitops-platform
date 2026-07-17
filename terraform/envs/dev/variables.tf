variable "aws_region" {
  type    = string
  default = "us-west-2"
}

variable "project_name" {
  type    = string
  default = "devsecops-platform"
}

variable "ecr_repository_name" {
  type    = string
  default = "devsecops-api"
}

variable "github_org" {
  type    = string
  default = "jasanihardik"
}

variable "github_repo" {
  type    = string
  default = "devsecops-eks-gitops-platform"
}

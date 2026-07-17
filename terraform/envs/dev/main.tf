terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "vpc" {
  source       = "../../modules/vpc"
  project_name = var.project_name
}

module "ecr" {
  source          = "../../modules/ecr"
  repository_name = var.ecr_repository_name
}

module "eks" {
  source       = "../../modules/eks"
  cluster_name = "${var.project_name}-dev"
  subnet_ids   = module.vpc.private_subnet_ids
}

module "github_oidc" {
  source             = "../../modules/iam_github_oidc"
  github_org         = var.github_org
  github_repo        = var.github_repo
  ecr_repository_arn = module.ecr.repository_arn
}

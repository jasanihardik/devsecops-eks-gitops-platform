# Placeholder IRSA module for workload identity.
# Add the EKS OIDC provider ARN and service account subject when enabling AWS access from pods.

variable "role_name" {
  type = string
}

output "role_name" {
  value = var.role_name
}

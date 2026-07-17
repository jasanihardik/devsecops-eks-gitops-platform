# Security Controls

This project uses layered DevSecOps controls.

| Layer | Control |
|---|---|
| Source code | CodeQL SAST |
| Dependencies | Dependency Review and Dependabot |
| Secrets | Gitleaks and Trivy secret scanning |
| Container | Trivy image scan |
| IaC/Kubernetes | Trivy configuration scan |
| Runtime | Kubernetes security context, resource limits, probes, NetworkPolicy |
| Cloud auth | GitHub OIDC to AWS IAM role |
| DAST | OWASP ZAP baseline against authorized environments |

## Responsible Scanning

Only run ZAP or other security tools against applications and environments you own or are explicitly authorized to test.

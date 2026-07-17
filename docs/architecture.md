# Architecture

This project demonstrates a DevSecOps delivery platform around a Python FastAPI service.

## Main Flows

1. Developer opens a pull request.
2. CI runs linting, tests, secret scan, filesystem/IaC scan, and Docker build validation.
3. CodeQL and dependency review provide additional security quality gates.
4. Main branch release builds and scans a Docker image.
5. Release workflow can publish the image to Amazon ECR using GitHub OIDC.
6. Argo CD monitors Git-tracked Kubernetes manifests and reconciles them into the cluster.
7. Prometheus, Grafana, structured logs, and OpenTelemetry support troubleshooting and operations.

## Design Goals

- Keep Git as source of truth.
- Use small, auditable pipeline stages.
- Fail early for tests, vulnerabilities, and misconfigurations.
- Prefer short-lived cloud credentials over static secrets.
- Provide runbooks so engineers can self-serve common issues.

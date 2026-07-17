# DevSecOps EKS GitOps Platform

End-to-end DevOps and DevSecOps portfolio project for a Python FastAPI microservice. This repo demonstrates CI/CD, Docker, Kubernetes, AWS EKS/ECR, Terraform, Argo CD GitOps, security scanning, observability, release readiness, runbooks, and operational troubleshooting.

## Tech Stack

| Area | Tools |
|---|---|
| Application | Python, FastAPI, Pydantic, PyTest |
| CI/CD | GitHub Actions, Jenkinsfile |
| Containers | Docker, Docker Compose |
| Kubernetes | Kubernetes manifests, Kustomize overlays, probes, HPA, NetworkPolicy |
| Cloud/IaC | AWS EKS, ECR, IAM, Terraform modules |
| GitOps | Argo CD Application manifests |
| Security | CodeQL, Trivy, Gitleaks, Dependency Review, Dependabot, OWASP ZAP baseline |
| Observability | Prometheus metrics, Grafana dashboard, OpenTelemetry Collector, structured logs |
| Operations | Smoke tests, runbooks, troubleshooting guide, postmortem template |

## Architecture

```mermaid
flowchart LR
    Dev[Developer PR / Push] --> GH[GitHub Repository]
    GH --> GHA[GitHub Actions CI]
    GHA --> Test[Lint + Unit/API Tests]
    GHA --> Sec[CodeQL + Trivy + Gitleaks + Dependency Review]
    GHA --> Build[Docker Build]
    Build --> ECR[Amazon ECR]
    GHA --> GitOps[Update GitOps Manifests]
    GitOps --> Argo[Argo CD]
    Argo --> EKS[Amazon EKS]
    EKS --> App[FastAPI Service]
    App --> Prom[Prometheus]
    Prom --> Graf[Grafana]
    App --> OTel[OpenTelemetry Collector]
```

## Local Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

Open:

- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health
- Readiness: http://localhost:8000/ready
- Metrics: http://localhost:8000/metrics

## Run Tests

```bash
pytest -q
```

## Run with Docker Compose

```bash
docker compose up --build
```

Services:

- App: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- OpenTelemetry Collector: http://localhost:4318

Default Grafana login is configured for local demo only. Change it before real use.

## Project Structure

```text
.
├── app/                         # FastAPI application
├── tests/                       # Unit and API tests
├── docker/                      # Dockerfile
├── scripts/                     # smoke and utility scripts
├── .github/workflows/           # GitHub Actions CI/CD/security workflows
├── k8s/                         # Kubernetes base and overlays
├── argocd/                      # Argo CD app manifests
├── terraform/                   # AWS IaC skeleton/modules
├── monitoring/                  # Prometheus, Grafana, OpenTelemetry configs
├── docs/                        # architecture, runbooks, postmortems
├── Jenkinsfile                  # Jenkins pipeline example
├── docker-compose.yml           # Local stack
├── Makefile                     # Common commands
└── README.md
```

## CI/CD Flow

1. Pull request triggers linting, unit/API tests, secret scan, filesystem scan, and container build validation.
2. CodeQL scans Python code for security issues.
3. Dependency Review checks dependency changes on pull requests.
4. Main branch release builds a Docker image, scans it, and pushes it to Amazon ECR.
5. GitOps deployment is represented through Argo CD application manifests and Kustomize overlays.

## Security Controls

| Control | Location |
|---|---|
| CodeQL SAST | `.github/workflows/codeql.yml` |
| Dependency Review | `.github/workflows/dependency-review.yml` |
| Trivy filesystem and image scan | `.github/workflows/ci.yml`, `.github/workflows/release.yml` |
| Gitleaks secret scan | `.github/workflows/ci.yml` |
| Dependabot | `.github/dependabot.yml` |
| OWASP ZAP baseline | `.github/workflows/dast-zap.yml` |
| Kubernetes NetworkPolicy | `k8s/base/networkpolicy.yaml` |
| Health/readiness probes | `k8s/base/deployment.yaml` |

## Kubernetes Local Demo

Use kind, minikube, Docker Desktop Kubernetes, or any local cluster.

```bash
kubectl apply -k k8s/overlays/dev
kubectl get pods -n devsecops-demo
kubectl port-forward svc/devsecops-api 8000:8000 -n devsecops-demo
./scripts/smoke_test.sh http://localhost:8000
```

## AWS/Terraform Notes

Terraform code is provided as a production-style skeleton for ECR, EKS, VPC, GitHub OIDC, and IRSA. It is intentionally parameterized and should be reviewed before use in a real AWS account.

```bash
cd terraform/envs/dev
terraform init
terraform fmt -recursive
terraform validate
terraform plan
```

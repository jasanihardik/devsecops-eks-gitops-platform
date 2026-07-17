# Troubleshooting Guide

## CI Fails at Lint

Run locally:

```bash
ruff check .
black --check .
```

## Tests Fail Locally

```bash
pytest -q -vv
```

## Docker Build Fails

```bash
docker build -f docker/Dockerfile -t devsecops-api:debug .
```

## Service Is Not Ready

```bash
curl -v http://localhost:8000/health
curl -v http://localhost:8000/ready
```

## Kubernetes Pod Is Not Ready

```bash
kubectl describe pod -l app=devsecops-api -n devsecops-demo
kubectl logs -l app=devsecops-api -n devsecops-demo --tail=200
```

# Runbook: High Error Rate

## Symptoms

- Grafana shows elevated 5xx responses.
- API clients report failures.
- Smoke checks fail intermittently.

## Investigation

```bash
kubectl logs deploy/devsecops-api -n devsecops-demo --tail=300
kubectl describe pods -n devsecops-demo
kubectl top pods -n devsecops-demo
```

Check Prometheus:

```promql
sum(rate(http_requests_total{status=~"5.."}[5m]))
```

## Mitigation

- Roll back recent deployment if errors started after release.
- Increase resources if CPU or memory throttling is visible.
- Disable the failing feature path if feature flags are available.
- Add a regression test for the failed endpoint.

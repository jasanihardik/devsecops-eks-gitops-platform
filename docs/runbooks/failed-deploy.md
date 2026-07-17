# Runbook: Deployment Stuck or Failed

## Symptoms

- Argo CD app shows OutOfSync or Degraded
- New image tag exists but pods did not roll
- Smoke test fails after deployment
- Pods are CrashLoopBackOff or not Ready

## Quick Checks

```bash
kubectl get pods -n devsecops-demo
kubectl describe deploy devsecops-api -n devsecops-demo
kubectl get events -n devsecops-demo --sort-by=.lastTimestamp
kubectl logs deploy/devsecops-api -n devsecops-demo --tail=200
```

## Common Causes

- Wrong image tag
- Image pull error
- Readiness probe path mismatch
- Missing ConfigMap or Secret
- Insufficient CPU or memory
- Bad application startup path

## Mitigation

1. Identify last known good image tag.
2. Revert the GitOps overlay to the previous tag.
3. Let Argo CD sync the rollback.
4. Run smoke tests.
5. Create a postmortem note if the issue affected users.

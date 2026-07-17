# Observability

## Signals

- Metrics exposed at `/metrics`
- Health endpoint at `/health`
- Readiness endpoint at `/ready`
- Structured JSON request logs
- OpenTelemetry Collector configuration for local telemetry export
- Grafana dashboard for request rate and latency

## Useful PromQL

```promql
sum(rate(http_requests_total[5m])) by (path)
```

```promql
histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, path))
```

```promql
sum(rate(http_requests_total{status=~"5.."}[5m]))
```

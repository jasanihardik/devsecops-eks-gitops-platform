#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://localhost:8000}"

echo "Running smoke checks against ${BASE_URL}"
curl -fsS "${BASE_URL}/health" | grep -q "ok"
curl -fsS "${BASE_URL}/ready" | grep -q "ready"
curl -fsS "${BASE_URL}/api/v1/items" | grep -q "sample-item"
echo "Smoke checks passed"

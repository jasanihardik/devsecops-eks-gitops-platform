#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://localhost:8000}"
MAX_ATTEMPTS="${2:-30}"

for attempt in $(seq 1 "${MAX_ATTEMPTS}"); do
  if curl -fsS "${BASE_URL}/ready" >/dev/null 2>&1; then
    echo "Service is ready"
    exit 0
  fi
  echo "Waiting for service readiness... attempt ${attempt}/${MAX_ATTEMPTS}"
  sleep 2
done

echo "Service did not become ready" >&2
exit 1

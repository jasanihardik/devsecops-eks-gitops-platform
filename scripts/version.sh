#!/usr/bin/env bash
set -euo pipefail

if [[ -n "${GITHUB_RUN_NUMBER:-}" ]]; then
  echo "$(date +%Y.%m.%d)-${GITHUB_RUN_NUMBER}-${GITHUB_SHA::7}"
else
  echo "local-$(git rev-parse --short HEAD 2>/dev/null || echo dev)"
fi

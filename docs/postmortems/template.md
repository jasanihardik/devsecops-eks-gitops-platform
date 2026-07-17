# Blameless Postmortem Template

## Summary

Short description of what happened.

## Impact

Who or what was affected, duration, and severity.

## Timeline

| Time | Event |
|---|---|
| YYYY-MM-DD HH:MM | Issue detected |
| YYYY-MM-DD HH:MM | Mitigation started |
| YYYY-MM-DD HH:MM | Resolved |

## Detection

How was the issue detected?

- Alert
- Dashboard
- Smoke test
- User report

## Root Cause

Describe the underlying technical cause.

## Contributing Factors

- Missing test coverage
- Weak alert threshold
- Missing readiness check
- Incomplete runbook

## What Went Well

- Example: Rollback was fast

## What Went Poorly

- Example: Logs were not specific enough

## Corrective Actions

| Action | Owner | Due Date | Status |
|---|---|---|---|
| Add regression test | Hardik | YYYY-MM-DD | Open |
| Update runbook | Hardik | YYYY-MM-DD | Open |

## Prevention

How the system or process will change.

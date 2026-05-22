# Research: sources/arch-packaging/aurweb/test/test_statistics.py

## Purpose
Tests statistics counter calculations and Prometheus gauge export updates.

## Important symbols/config
- Fixtures generate controlled dataset with varied package ages, maintainer status, and request states.
- Parameterized `test_get_count` validates many counters (`package_count`, `orphan_count`, request status counts, etc.).
- Cache behavior test validates stale reads until fakeredis flush.
- `update_prometheus_metrics` verifies expected labeled gauge lines in registry output.

## Dependencies
- `aurweb.statistics.Statistics`, `update_prometheus_metrics`.
- Prometheus client registry output APIs.
- Cache backend via `cache._redis` (fakeredis in tests).

## Integration role
Guards observability and dashboard-facing metrics consistency.

## Risks and gaps
- Direct string matching in metrics output can be sensitive to exposition format changes.
- Counter expectations depend on fixture logic and seed assumptions.

## Study notes
- Useful baseline when adding new metrics or changing aging/status semantics.

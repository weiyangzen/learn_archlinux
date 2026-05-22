# Research: `sources/arch-packaging/aurweb/aurweb/statistics.py`

## Purpose
Computes and caches site-level package/user/request statistics for homepage counters and Prometheus gauges.

## Important Symbols / Config
- `cache_expire` from `[cache] expiry_time_statistics` (default 300s).
- Counter sets:
- `HOMEPAGE_COUNTERS`, `REQUEST_COUNTERS`
- `PROMETHEUS_USER_COUNTERS`, `PROMETHEUS_PACKAGE_COUNTERS`
- `Statistics` class:
- precomputes time windows (`seven_days`, `year`, etc.)
- builds base SQLAlchemy queries for users/packages/requests
- `get_count(counter)` pattern-matches counter names to specific filtered queries.
- `update_prometheus_metrics()`:
- updates `USERS` and `PACKAGES` gauges.
- computes grouped request metrics and updates `REQUESTS` gauge labels.
- Public accessors: `get_homepage_counts()`, `get_request_counts()`.

## Dependencies
- SQLAlchemy `func`.
- Internal: `aurweb.db`, `aurweb.time`, `aurweb.cache`, model constants, `aurweb.prometheus` gauges.

## Integration Role
Provides a shared statistics API for UI rendering and operational telemetry while reducing DB load through cache helpers.

## Risks
- Counter-name string dispatch in `get_count` can silently return `-1` on invalid keys.
- Metrics freshness tied to cache expiry may lag real-time state.
- Query assumptions about `ModifiedTS - SubmittedTS` thresholds encode business semantics that may need periodic review.

## Study Notes
Verify expected semantics for "updated"/"never_updated" categories with product requirements and historical data behavior.

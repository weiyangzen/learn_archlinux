# Research: sources/arch-packaging/aurweb/aurweb/testing/prometheus.py

## Purpose
Contains a single test helper to reset in-memory Prometheus-related counters/registries between tests.

## Important Symbols / Config
- `clear_metrics()`: clears `prometheus.PACKAGES`, `REQUESTS`, `SEARCH_REQUESTS`, and `USERS` containers.

## Dependencies
- `aurweb.prometheus` module globals.

## Integration Role
Prevents metric-state leakage across tests, enabling deterministic assertions for instrumentation behavior.

## Risks
- Assumes metrics are mutable containers exposing `.clear()`; API changes in `aurweb.prometheus` would break this helper.
- No guard for absent attributes.

## Study Notes
- Extremely small but important for test isolation in observability-related tests.

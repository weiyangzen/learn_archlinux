# Research: sources/arch-packaging/aurweb/test/test_metrics.py

## Purpose
Checks Prometheus exposure for search cache instrumentation after cache activity.

## Important Symbols/Config
- `db_query_cache`
- `prometheus_client.REGISTRY/generate_latest`

## Dependencies
- Test functions: 1
- Fixtures: setup, user
- Key imports: typing.Generator, pytest, prometheus_client.REGISTRY, prometheus_client.generate_latest, aurweb.db, aurweb.cache.db_query_cache, aurweb.models.account_type.USER_ID, aurweb.models.user.User

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 42 lines; confidence anchor is the named tests in this module.

## Risks
- Metric name changes can break test even when behavior is functionally equivalent.
- Global registry state can leak if fixture isolation regresses.

## Study Notes
- Asserts metric presence by scanning generated exposition text.
- Primary tests: test_search_cache_metrics

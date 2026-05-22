# Research: `sources/arch-packaging/aurweb/aurweb/cache.py`

## Purpose
Redis-backed caching helpers for callable results and SQLAlchemy query outcomes.

## Important Symbols / Config
- Module-global `_redis = redis_connection()`.
- `lambda_cache(key, value, expire=None)`: caches arbitrary callable output via `pickle`.
- `db_count_cache(key, query, expire=None)`: caches integer `query.count()`.
- `db_query_cache(key, query, expire=None)`: caches serialized `query.all()` with Prometheus hit/miss counters.
- `[cache] max_search_entries` controls whether search results are cached or bypassed when Redis dbsize is too large.

## Dependencies
- `pickle`, SQLAlchemy `orm.Query`.
- Internal: `aurweb.aur_redis`, `aurweb.config`, `aurweb.prometheus.SEARCH_REQUESTS`.

## Integration Role
Central cache primitive used by `statistics.py` and other query-heavy paths to reduce DB pressure and expose cache effectiveness metrics.

## Risks
- Pickle deserialization assumes trusted cache contents; unsafe if Redis is shared with untrusted writers.
- Global redis handle bound at import-time can complicate runtime backend switches.
- Cache key design responsibility is delegated to callers; collisions can cause subtle data bugs.

## Study Notes
Trace callers and key-generation patterns (`util.hash_query` usage, etc.) to assess cache correctness and eviction strategy.

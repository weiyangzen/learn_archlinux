# Research: sources/arch-packaging/aurweb/test/test_cache.py

## Purpose
Verifies DB query/count caching behavior and cache invalidation using fake Redis-backed cache layer.

## Important Symbols / Config
- Autouse fixture clears fakeredis cache between tests.
- `user` fixture seeds data for repeat query/count operations.
- Tests `cache.db_count` and `cache.db_query` semantics, including repeated calls and mutation effects.
- Uses mocked config toggles to enable/shape cache behavior under test.

## Dependencies
- Modules: `aurweb.cache`, `aurweb.config`, `aurweb.db`.
- Model: `User`.
- `unittest.mock` for runtime configuration overrides.

## Integration Role
Ensures caching layer does not return stale/miscounted DB-backed data in common paths.

## Risks
- Fake Redis behavior may diverge from production Redis edge cases (TTL/network/errors).

## Study Notes
- Focus is logical correctness of cache wrappers rather than raw Redis client semantics.

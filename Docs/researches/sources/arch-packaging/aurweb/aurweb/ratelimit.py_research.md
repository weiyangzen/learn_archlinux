# Research: `sources/arch-packaging/aurweb/aurweb/ratelimit.py`

## Purpose
Implements API rate-limit accounting and threshold checks with dual backend modes: Redis cache or database fallback.

## Important Symbols / Config
- Redis path `_update_ratelimit_redis(request, pipeline)`:
- window key `ratelimit-ws:{host}` and request counter `ratelimit:{host}`.
- window reset based on `[ratelimit] window_length`.
- DB path `_update_ratelimit_db(request)`:
- deletes expired `ApiRateLimit` rows.
- creates/increments host record inside `db.begin()` with deadlock retry wrappers.
- `update_ratelimit(...)` chooses path based on `[ratelimit] cache` boolean.
- `check_ratelimit(request)` returns `True` when requests exceed `[ratelimit] request_limit`.
- Client ID source: `util.get_client_ip`.

## Dependencies
- `fastapi`, `redis.client.Pipeline`.
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.time`, `aurweb.aur_redis`, `aurweb.models.ApiRateLimit`, logger.

## Integration Role
Protective control for RPC/API abuse prevention, designed to remain functional even when Redis caching is disabled.

## Risks
- DB fallback can become heavy under high request volume.
- Correctness depends on trusted client IP extraction and proxy/header setup outside this module.
- Pipeline operations are multi-step; partial failures could desync window/request keys.

## Study Notes
Review where `check_ratelimit` is enforced in routes and validate reverse-proxy IP handling assumptions.

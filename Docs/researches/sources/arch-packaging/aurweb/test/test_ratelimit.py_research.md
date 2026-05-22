# Research: sources/arch-packaging/aurweb/test/test_ratelimit.py

## Purpose
Validates API rate-limiting behavior across Redis-backed and DB-backed paths.

## Important symbols/config
- Target function: `check_ratelimit`.
- Fixtures: `pipeline` clears `ratelimit-ws:*` and `ratelimit:*` keys.
- Config mocks: `mock_config_getint` (`request_limit=4`, `window_length=100`), `mock_config_getboolean`, `mock_config_get`.
- Tests: `test_ratelimit_redis`, `test_ratelimit_db`.

## Dependencies
- `aurweb.aur_redis.redis_connection` + Redis pipeline API.
- `ApiRateLimit` model for DB fallback.
- Request stub: `aurweb.testing.requests.Request`.

## Integration role
Guards operational anti-abuse behavior and reset mechanics in both cache and database modes.

## Risks and gaps
- Test comments mention potential environment path differences; behavior may depend on configured backend.
- Uses fixed host/test client assumptions for key names.

## Study notes
- Useful when changing config knobs or cache strategy in ratelimit middleware/helpers.

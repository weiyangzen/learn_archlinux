# Research: `sources/arch-packaging/aurweb/aurweb/aur_redis.py`

## Purpose
Provides shared Redis connection abstraction with a fake in-memory fallback when Redis caching is not enabled.

## Important Symbols / Config
- Global `pool` memo for persistent pool/handle reuse.
- `FakeConnectionPool`: wraps `fakeredis.FakeStrictRedis` to mimic pool lifecycle.
- `redis_connection()`: returns fake redis handle when `[options] cache != redis`; otherwise creates real `ConnectionPool` from `[options] redis_address`.
- `kill_redis()`: disconnect/reset global pool.
- Optional tracing: Redis OpenTelemetry instrumentation when `[tracing] otlp_endpoint` is set.

## Dependencies
- External: `redis`, `fakeredis`.
- Internal: `aurweb.config`, `aurweb.aur_logging`.

## Integration Role
Core cache dependency for modules like `cache.py`, `asgi.py` traceback de-duplication, and `ratelimit.py`. It normalizes call-sites so they can consume a Redis-like interface regardless of backend mode.

## Risks
- Global mutable pool can complicate concurrent test isolation if not reset.
- Fake/real behavior divergence may hide production-only issues.
- If redis URL is misconfigured, failure occurs at first real pool initialization.

## Study Notes
When debugging cache/rate-limit behavior, first confirm `[options] cache` mode to know whether fake or real backend path is active.

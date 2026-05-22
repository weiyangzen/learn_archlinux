# Research: sources/arch-packaging/aurweb/test/test_redis.py

## Purpose
Tests Redis stub behavior selected when cache option is effectively disabled.

## Important symbols/config
- Fixture `redis` monkeypatches `aurweb.config.get` to return `"none"`, then rehashes config.
- Test `test_redis_stub` covers `get/set/expire/delete` semantics.

## Dependencies
- `aurweb.aur_redis.redis_connection`.
- Global config reload via `aurweb.config.rehash()`.

## Integration role
Ensures fallback in-memory/stub Redis contract remains compatible with expected Redis-like calls.

## Risks and gaps
- Only basic key operations covered; no pipeline/TTL edge-case breadth.
- Relies on config-global mutation; ordering with other tests can matter if isolation breaks.

## Study notes
- Good reference for expected behavior when no real Redis server is configured.

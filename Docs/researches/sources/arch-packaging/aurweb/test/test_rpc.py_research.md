# Research: sources/arch-packaging/aurweb/test/test_rpc.py

## Purpose
Large integration suite for RPC v5 behavior (classic `/rpc` and OpenAPI-like `/rpc/v5/*` endpoints), covering info/search/suggest semantics, validation errors, ETag/caching, rate limiting, JSONP, and result-limit enforcement.

## Important symbols/config
- Rich data fixtures create packages, dependencies, relations, groups/licenses, keywords, co-maintainers, and votes.
- Key model constants/modules: dependency/relation type IDs (`dt`, `rt`, `DEPENDS_ID`, `PROVIDES_ID`).
- Config/rate tests: mocked `request_limit/window_length`, mocked `max_rpc_results`.
- Utility checks: documentation read path, URLPath for split package bases, omission of empty dependency keys.
- Coverage includes malformed requests (missing/invalid `v`, `type`, `by`, callback naming), POST parity, and 304 behavior.

## Dependencies
- `aurweb.rpc`, `aurweb.scripts.popupdate`, Redis connection pipeline, FastAPI `TestClient`.
- Serialization via `orjson`.
- DB-backed fixtures across many ORM models.

## Integration role
Defines API contract consumed by AUR clients and tooling; this is a critical compatibility guard.

## Risks and gaps
- High strictness in full-payload assertions; schema field changes can trigger many updates.
- Relies on seeded/test data ordering in several checks.
- Complex fixture setup means failures may originate from shared state assumptions.

## Study notes
- For RPC changes, start with failing test category: input validation, payload shape, search semantics, cache/headers, or OpenAPI wrappers.

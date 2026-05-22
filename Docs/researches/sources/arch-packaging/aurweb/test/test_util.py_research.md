# Research: sources/arch-packaging/aurweb/test/test_util.py

## Purpose
Unit tests for assorted utility/filter helpers: rounding, git hash prefix search, async error wrapping, URL/key parsing, pagination sanitization, and query hashing.

## Important symbols/config
- `filters.do_round` rounding semantics.
- `util.git_search` shortest unique prefix behavior.
- `util.error_or_result` wraps route exceptions into JSON 500 payload.
- URL validation (`valid_homepage`) permits http/https, rejects malformed/unsupported schemes.
- SSH parsing: `parse_ssh_key`, `parse_ssh_keys` with blank lines and invalid prefixes.
- `sanitize_params` parameterized normalization of offset/per-page values.
- `hash_query` deterministic hashes validated across query-shape variants.

## Dependencies
- FastAPI response types, `Request` test wrapper.
- DB query objects (`User`) used by `hash_query` tests.

## Integration role
Provides low-level behavioral contract for many shared helpers that can silently affect multiple endpoints.

## Risks and gaps
- Query-hash expected digests are highly implementation-sensitive.
- SSH parsing tests assume specific split/token behavior.

## Study notes
- High leverage file: helper regressions here propagate widely.

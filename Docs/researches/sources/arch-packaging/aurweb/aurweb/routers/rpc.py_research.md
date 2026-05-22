# Research: sources/arch-packaging/aurweb/aurweb/routers/rpc.py

## Purpose
Implements AUR RPC API routing, including legacy query style (`/rpc`) and OpenAPI-style versioned endpoints (`/rpc/v{version}/...`).

## Important Symbols / Config
- Core functions:
- `parse_args(...)`: preserves legacy `arg` vs `arg[]` ordering semantics.
- `rpc_request(...)`: central request executor with rate limiting, callback handling, ETag, and conditional response.
- `JSONP_EXPR`: callback validation regex.
- Routes:
- Legacy GET/POST `/rpc` and temporary `/rpc.php` aliases.
- Versioned info/search/suggest GET + JSON POST variants.
- Dependencies on defaults:
- `defaults.RPC_SEARCH_BY`

## Dependencies
- RPC engine: `aurweb.rpc.RPC` and `documentation()`.
- Rate limiting: `check_ratelimit(request)`.
- Serialization: `orjson` with sorted keys for stable ETag generation.
- FastAPI request parsing for query/form/json payloads.

## Integration Role
Public API façade for AUR package metadata and search; normalizes multiple transport styles while maintaining backward compatibility.

## Risks
- Uses MD5 for ETag hashing (acceptable for cache identity but not cryptographic integrity).
- Legacy `arg`/`arg[]` behavior is intentionally odd and could confuse client implementers.
- JSON POST handlers do runtime type checks; malformed clients get explicit RPC-style error payloads.

## Study Notes
- Conditional request support returns `304 Not Modified` when `If-None-Match` matches computed ETag.
- JSONP is supported with strict callback name filtering.

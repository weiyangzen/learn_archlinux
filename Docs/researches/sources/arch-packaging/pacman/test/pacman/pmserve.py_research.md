# Research: sources/arch-packaging/pacman/test/pacman/pmserve.py

## Purpose
Lightweight threaded HTTP fixture server used by tests that need controlled download/HTTP behavior.

## Important symbols/config
- `pmHTTPServer`: alias subclass of `ThreadingHTTPServer`.
- `pmHTTPRequestHandler` helpers:
  - `respond()`, `respond_bytes()`, `respond_string()`
  - `parse_range_bytes()` for `Range: bytes=start-end` parsing
  - custom `log_message()` writing to configurable logfile handle/callable
- `pmStringHTTPRequestHandler`:
  - `responses` dict route map
  - supports path-specific, fallback (`''`), dict responses (`code`/`headers`/`body`), raw bytes, plain string.

## Dependencies
- Standard: `http.server`, `http`, `re`, `sys`.

## Integration role
- Instantiated via `pmtest.add_simple_http_server`; enables deterministic network-like tests without external connectivity.

## Risks
- Partial range response sets `Content-Range` using response length rather than full entity length; sufficient for test harness but not full HTTP compliance.
- GET-only implementation.

## Study notes
- Design intentionally favors concise fixture declaration over protocol completeness.

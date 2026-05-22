# Research: sources/arch-packaging/aurweb/test/test_rss.py

## Purpose
Tests RSS feed endpoints for package submissions and modifications, including item ordering/limits and cache-header behavior.

## Important symbols/config
- Fixture creates 101 packages to verify hard limit of 100 feed items.
- Endpoints: `/rss/` and `/rss/modified`.
- Header tests: `Cache-Control`, `ETag`, `Last-Modified`, conditional requests with `If-None-Match`, and cache expiry simulation via mocked `time.time`.

## Dependencies
- `lxml.etree` XML parsing.
- FastAPI app client and `aurweb` DB/time helpers.

## Integration role
Protects syndication correctness and HTTP caching contract for feed consumers.

## Risks and gaps
- Last-Modified regex expects specific timestamp format.
- Cache-expiry test relies on mocked wall clock and implementation-specific expiration window assumptions.

## Study notes
- If feed cache middleware changes, revisit ETag and 304 tests first.

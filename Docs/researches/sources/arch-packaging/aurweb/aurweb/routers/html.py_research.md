# Research: sources/arch-packaging/aurweb/aurweb/routers/html.py

## Purpose
Holds core site-level HTML routes: favicon redirect, language switching, homepage/dashboard rendering, archive checksum retrieval, Prometheus metrics endpoint, and a test 503 endpoint.

## Important Symbols / Config
- Routes:
- `GET /favicon.ico`
- `POST /language`
- `GET /`
- `GET /{archive}.sha256`
- `GET /metrics`
- `GET /raisefivethree`
- Config usage:
- `cache.expiry_time_statistics`
- `mkpkglists.archivedir`
- `options.disable_http_login`
- `options.permanent_cookie_timeout`
- Prometheus env toggle: `PROMETHEUS_MULTIPROC_DIR`

## Dependencies
- Stats/data services: `statistics.get_homepage_counts`, `updated_packages`, `query_voted`, `query_notified`.
- DB joins across `Package`, `PackageBase`, `PackageComaintainer`, `User`, `PackageRequest`.
- Template pipeline: `make_context`, `render_template`.
- Cookie handling for language persistence.

## Integration Role
Acts as top-level web entry router and authenticated dashboard assembler. It combines package maintenance views, request summaries, and metrics exposure used by operations monitoring.

## Risks
- Homepage query logic is dense and could become a latency hotspot for authenticated users.
- `/{archive}.sha256` is broad path matching and depends on filesystem data correctness.
- Metrics route availability is environment-sensitive; misconfigured multiprocess directory yields 503.

## Study Notes
- Language route preserves query strings via explicit `q` form field.
- For guests, language preference is cookie-based; for authenticated users, it is persisted on `User.LangPreference`.

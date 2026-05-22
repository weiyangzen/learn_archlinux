# Research: `sources/arch-packaging/aurweb/aurweb/prometheus.py`

## Purpose
Defines Prometheus metrics and instrumentation callbacks for HTTP and RPC traffic in FastAPI.

## Important Symbols / Config
- Global instrumentator: `_instrumentator = Instrumentator()` and accessor `instrumentator()`.
- Custom metrics:
- `SEARCH_REQUESTS` counter (`cache` label).
- `USERS`, `PACKAGES`, `REQUESTS` gauges (multiprocess `livemax`).
- Routing helper `get_matching_route_path(scope, routes, route_name=None)` adapted from `starlette_exporter`.
- Middleware callbacks:
- `http_requests_total()` counter by `method/path/status_class`.
- `http_api_requests_total()` counter by RPC `type/status_class` for `/rpc` path.

## Dependencies
- `prometheus_client`, `prometheus_fastapi_instrumentator`, `starlette.routing`.
- Internal logging.

## Integration Role
Observability spine for request-volume and service-shape monitoring. Consumed by `asgi.py` at app setup and by `statistics.py` for gauge updates.

## Risks
- Route-path resolution depends on scope/router availability; missing scope fields skip metrics.
- High-cardinality path labels can increase metric cardinality if route normalization fails.

## Study Notes
Inspect deployed scrape configs and multiprocess collector setup (`PROMETHEUS_MULTIPROC_DIR`) for correctness.

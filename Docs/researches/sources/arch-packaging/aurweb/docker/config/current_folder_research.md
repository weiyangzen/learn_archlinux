# Folder Research: sources/arch-packaging/aurweb/docker/config

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 5
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/aurweb/docker/config/grafana`

## Direct File Signals

### `sources/arch-packaging/aurweb/docker/config/aurweb-cron`

- Status: `OK`
- Defines scheduled maintenance/refresh jobs for an `aurweb` containerized deployment via cron. It centralizes periodic background tasks that keep package metadata, user/package maintenance state, popularity counters, a...
- - `AUR_CONFIG='/aurweb/conf/config'`: environment variable passed to cron job shells so `aurweb-*` commands resolve runtime configuration.

### `sources/arch-packaging/aurweb/docker/config/nginx.conf`

- Status: `OK`
- Primary Nginx runtime config for the aurweb Docker environment. It terminates TLS, exposes HTTP/2, serves archive artifacts, routes main web traffic to FastAPI, and proxies Git/cgit endpoints to dedicated upstreams.
- - Global process settings:

### `sources/arch-packaging/aurweb/docker/config/prometheus.yml`

- Status: `OK`
- Minimal Prometheus scrape configuration for observability in the aurweb Docker stack, collecting metrics from Tempo and the FastAPI-based aurweb service.
- - `global.scrape_interval: 60s`: cluster-wide scrape cadence set to one minute.

### `sources/arch-packaging/aurweb/docker/config/tempo.yml`

- Status: `OK`
- Configures Grafana Tempo for local trace ingestion, short-term local storage, query SLO targets, and metrics generation exported to Prometheus in the aurweb Docker stack.
- - Core server:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

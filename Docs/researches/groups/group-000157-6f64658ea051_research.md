# Group Research: group-000157-6f64658ea051

## Scope Summary
This group contains four operational config files for the aurweb Docker setup:
- `aurweb-cron` for background maintenance cadence.
- `nginx.conf` for ingress, TLS termination, and backend routing.
- `prometheus.yml` for metric scraping targets.
- `tempo.yml` for trace ingestion, local retention, and metric generation.

## Cross-File Integration
- `nginx.conf` fronts application access and routes requests toward `fastapi`, `cgit-fastapi`, and smartgit socket handlers.
- `aurweb-cron` maintains freshness and periodic housekeeping for data surfaced by application endpoints.
- `tempo.yml` sends derived telemetry to Prometheus via remote-write.
- `prometheus.yml` scrapes both Tempo and aurweb endpoints, closing the observability loop.

## Group-Level Risks
- Security: Nginx allows legacy TLS versions and runs as root.
- Reliability: static service-target assumptions and local-only Tempo storage.
- Operations: high-frequency cron entries may overlap under load.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/docker/config/aurweb-cron_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/config/nginx.conf_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/config/prometheus.yml_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/config/tempo.yml_research.md`

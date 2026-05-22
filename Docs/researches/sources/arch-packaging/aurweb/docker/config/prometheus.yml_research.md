# Research: sources/arch-packaging/aurweb/docker/config/prometheus.yml

## Purpose
Minimal Prometheus scrape configuration for observability in the aurweb Docker stack, collecting metrics from Tempo and the FastAPI-based aurweb service.

## Important Symbols And Config
- `global.scrape_interval: 60s`: cluster-wide scrape cadence set to one minute.
- `scrape_configs`:
- `job_name: tempo` targeting `tempo:3200` with label `instance: tempo`.
- `job_name: aurweb` targeting `fastapi:8000` with label `instance: aurweb`.

## Dependencies
- Prometheus server loading this file.
- Reachable endpoints:
- Tempo metrics endpoint on `tempo:3200`.
- aurweb metrics-exporting endpoint on `fastapi:8000`.
- Docker DNS/service naming consistency (`tempo`, `fastapi`).

## Integration Role
Provides the metrics ingestion baseline that supports tracing metrics generation (Tempo remote write path also points back to Prometheus in this stack).

## Risks
- Only static targets are defined; no service discovery or redundancy.
- 60s interval may be too coarse for short-lived spikes/incident diagnosis.
- Assumes `fastapi:8000` exposes Prometheus-compatible metrics endpoint.

## Study Notes
- Labels are sparse and fixed; scaling to multiple replicas would require relabeling or dynamic target discovery.
- Tight coupling with `tempo.yml` remote-write setup implies Prometheus availability is critical for end-to-end tracing metrics.

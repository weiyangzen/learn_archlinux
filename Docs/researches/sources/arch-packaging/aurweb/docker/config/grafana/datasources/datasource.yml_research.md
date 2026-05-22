# Research: sources/arch-packaging/aurweb/docker/config/grafana/datasources/datasource.yml

## Purpose
This file is a Grafana provisioning manifest (`apiVersion: 1`) that declares the default observability datasources for the aurweb Docker environment. It ensures deterministic startup state by removing pre-existing `Prometheus` and `Tempo` datasource entries and then recreating them with fixed settings.

## Important symbols and config
- `deleteDatasources`: Removes datasource names `Prometheus` and `Tempo` before re-provisioning, reducing stale UI config drift.
- `datasources[Prometheus]`:
  - `type: prometheus`, `uid: prometheus`, `url: http://prometheus:9090`, `access: proxy`, `orgId: 1`, `editable: false`.
  - `jsonData.timeInterval: 1m` sets query resolution/interval expectation for dashboards.
- `datasources[Tempo]`:
  - `type: tempo`, `uid: tempo`, `url: http://tempo:3200`, `access: proxy`, `orgId: 1`, `editable: false`.
  - `jsonData.tracesToMetrics.datasourceUid: 'prometheus'` links trace-to-metrics features to the Prometheus datasource.
  - `serviceMap.datasourceUid: 'prometheus'`, `nodeGraph.enabled: true`, `search.hide: false`.
  - `traceQuery` time shifts and `spanBar` (`type: Tag`, `tag: http.path`) tune Tempo trace exploration UX.

## Dependencies
- Runtime dependency on Grafana datasource provisioning loader.
- Network/service dependencies inside Docker compose-style service DNS:
  - `prometheus` service on `9090`.
  - `tempo` service on `3200`.
- Semantic dependency on UID consistency: Tempo config references Prometheus by `datasourceUid: prometheus`.

## Integration role
The file integrates metrics and traces in Grafana for aurweb local/containerized observability. It acts as baseline infra config so dashboards and Tempo trace navigation work without manual datasource setup.

## Risks and operational notes
- Hard-coded service hostnames/ports assume matching container names and exposed ports; renames break datasource connectivity.
- `editable: false` protects baseline config but blocks ad-hoc UI edits unless provisioning is changed.
- `orgId: 1` assumes default org; multi-org deployments may require duplication or templating.
- Time-shift values in `traceQuery`/`tracesToMetrics` can confuse correlation windows if underlying scrape/trace retention differs.

## Study notes
- Verify corresponding Docker services and compose definitions keep names `prometheus` and `tempo`.
- If extending observability (Loki/Jaeger/etc.), follow this provisioning pattern: explicit UID assignment + deletion guard.
- For production-like environments, consider externalized environment-specific URLs and org-aware provisioning overlays.

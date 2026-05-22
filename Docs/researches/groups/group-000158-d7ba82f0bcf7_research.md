# Group Research Trace: group-000158-d7ba82f0bcf7

## Scope summary
- Worker slot: `74`
- Group id: `group-000158-d7ba82f0bcf7`
- Manifest file count: `1`
- Source area: aurweb Docker observability provisioning for Grafana datasources.

## Group findings
The group contains a single Grafana datasource provisioning YAML that defines two core datasources (`Prometheus`, `Tempo`) and explicitly wires Tempo trace-to-metric/service-map features to Prometheus via UID linkage. The file enforces deterministic state by deleting same-named datasources before re-adding immutable definitions.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/docker/config/grafana/datasources/datasource.yml_research.md`

# Research: sources/arch-packaging/aurweb/docker/config/tempo.yml

## Purpose
Configures Grafana Tempo for local trace ingestion, short-term local storage, query SLO targets, and metrics generation exported to Prometheus in the aurweb Docker stack.

## Important Symbols And Config
- Core server:
- `stream_over_http_enabled: true`.
- `http_listen_address: tempo`, `http_listen_port: 3200`, `log_level: info`.
- Query frontend SLOs:
- Search duration SLO `5s`, throughput SLO `1.073741824e+09`.
- Trace-by-id duration SLO `5s`.
- Ingestion/distribution:
- OTLP HTTP receiver endpoint `tempo:4318`.
- `log_received_spans.enabled: false`, `metric_received_spans.enabled: false`.
- Storage lifecycle:
- `ingester.max_block_duration: 5m`.
- `compactor.compaction.block_retention: 1h`.
- Trace storage backend `local` with WAL `/tmp/tempo/wal` and blocks `/tmp/tempo/blocks`.
- Metrics generator:
- External label `source: tempo`.
- Generator WAL/traces paths under `/tmp/tempo/generator/`.
- Remote write to `http://prometheus:9090/api/v1/write` with exemplars enabled.
- Overrides:
- `metrics_generator_processors: [service-graphs, span-metrics, local-blocks]`.

## Dependencies
- Tempo runtime supporting configured components.
- Prometheus remote-write endpoint at `prometheus:9090`.
- Writable local filesystem paths under `/tmp/tempo`.
- OTLP trace producers sending to `tempo:4318`.

## Integration Role
Serves as the tracing backbone and trace-to-metrics transformer. It ingests application spans, stores traces locally for short windows, and emits derived telemetry to Prometheus for monitoring.

## Risks
- Local `/tmp`-based storage with 1-hour retention is non-durable and weak for post-incident forensics.
- Single local backend implies no high availability or replication.
- HTTP streaming enabled can widen exposure if internal network controls are insufficient.

## Study Notes
- Config is tuned for lightweight environments, not long-term retention clusters.
- Enabled processors indicate intent for service dependency graphing and span-level metric aggregation.

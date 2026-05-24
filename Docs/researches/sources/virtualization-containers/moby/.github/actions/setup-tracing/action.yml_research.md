# Research: sources/virtualization-containers/moby/.github/actions/setup-tracing/action.yml

Source group: `group-032305-935be5c6321e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/.github/actions/setup-tracing/action.yml`

### Purpose
Defines a reusable **composite GitHub Action** that boots an OpenTelemetry Collector sidecar in CI test jobs, captures traces to a file, and exports OTLP env vars for downstream test processes.

### Important symbols / configuration
- `name: Setup Tracing`, `description`: metadata for workflow reuse.
- `runs.using: composite`: this action is shell-step based, not Docker/JS action.
- Creates `/tmp/reports` and sets `chmod 777` so collector/container and job steps can write artifacts.
- Starts collector container:
  - `--net=host`
  - `--name otelcol`
  - Mounts:
    - `./otelcol-ci-config.yml -> /etc/otelcol-contrib/config.yaml`
    - `/tmp/reports -> /data`
  - Image: `otel/opentelemetry-collector-contrib:${OTEL_COLLECTOR_VERSION}`
  - Extra inline config override: `exporters::file::path: /data/otel-trace.jsonl`
- Detects Docker bridge IP:
  - `ip -f inet addr show docker0 | grep -Po 'inet \K[\d.]+'`
- Exports CI env:
  - `OTEL_EXPORTER_OTLP_ENDPOINT=http://${docker0_ip}:4318`
  - `OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf`
- Version pin:
  - `OTEL_COLLECTOR_VERSION: "0.144.0"`
  - Inline comment requires keeping Windows workflow version in sync (`.github/workflows/.windows.yml`).

### Dependencies
- Runtime tools: `docker`, `ip`, `grep` with PCRE (`-P`).
- Local config file: `otelcol-ci-config.yml` must exist at action runtime working dir.
- GitHub Actions env contract: writes to `${GITHUB_ENV}`.

### Integration role
Used as setup glue for trace-enabled test jobs: it provides a collector endpoint for instrumented tests and persists trace output to `/tmp/reports/otel-trace.jsonl` for later artifact collection/inspection.

### Risks / sharp edges
- Assumes Linux runner with `docker0` bridge and host networking semantics; fragile on nonstandard runner networking.
- `chmod 777` is broad; acceptable in ephemeral CI but weak security posture.
- No explicit teardown here; relies on job cleanup or external steps.
- Relative mount path (`./otelcol-ci-config.yml`) depends on working directory behavior.
- Cross-platform drift risk explicitly noted (Windows collector version synchronization).

### Study notes
- This action couples trace infra bootstrap + endpoint discovery in one place, reducing per-workflow duplication.
- The explicit file exporter override suggests stable artifact format expectations (`jsonl`) for post-test analysis tooling.


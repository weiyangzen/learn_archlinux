# Research: sources/virtualization-containers/moby/contrib/otel/compose.yaml

Source group: `group-032380-ab013d2888bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/contrib/otel/README.md`

**Purpose**
- Describes a local demo stack to validate Moby OTEL trace emission end-to-end.

**Important symbols / configuration**
- Requires daemon env var: `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318`.
- Trace viewers:
  - Jaeger UI: `http://localhost:16686`
  - Aspire Dashboard traces: `http://localhost:18888/traces`
- Service selection hint: choose `dockerd` in UI to inspect engine traces.

**Dependencies**
- Docker Compose runtime.
- A Moby engine process started with OTEL endpoint env var.
- OTEL collector + Jaeger + Aspire containers from `contrib/otel`.

**Integration role**
- Acts as operator guide tying together engine-side OTEL config and the `compose.yaml`/`otelcol.yaml` stack.
- Provides lifecycle commands (`docker compose up -d`, `docker compose down`, `unset ...`).

**Risks / caveats**
- Steps vary by execution mode (native binary vs devcontainer), so env var propagation to daemon can fail silently.
- Uses localhost endpoint assumptions; non-local or containerized daemon setups may need different routing.

**Study notes**
- This is documentation-only but critical for reproducing telemetry behavior during development and debugging.

---

## FILE: `sources/virtualization-containers/moby/contrib/otel/compose.yaml`

**Purpose**
- Defines a disposable three-service observability stack (`jaeger`, `aspire-dashboard`, `otelcol`) for local Moby OTEL testing.

**Important symbols / configuration**
- Compose project name: `moby-otel`.
- `jaeger`: `jaegertracing/all-in-one:latest`, exposes `16686`.
- `aspire-dashboard`: `mcr.microsoft.com/dotnet/nightly/aspire-dashboard`, exposes `18888`, anonymous access enabled via `DOTNET_DASHBOARD_UNSECURED_ALLOW_ANONYMOUS=true`.
- `otelcol`: `otel/opentelemetry-collector-contrib:latest`, exposes OTLP HTTP `4318`, depends on both viewers.
- `develop.watch` sync+restart maps local `otelcol.yaml` into collector config path for quick iteration.

**Dependencies**
- Relies on Docker Compose features including `develop.watch` support.
- Depends on service DNS names (`jaeger`, `aspire-dashboard`) used by collector exporter config.

**Integration role**
- Runtime scaffold that receives traces from `dockerd` and fans out via collector to two backends for visualization.

**Risks / caveats**
- `:latest` and `nightly` images reduce reproducibility and may introduce breaking changes.
- Anonymous dashboard access is intentionally insecure; suitable only for local/dev.
- `develop.watch` behavior may differ across Compose versions/platforms.

**Study notes**
- Port map indicates Moby expected transport in this setup is OTLP/HTTP (`4318`), aligning with README guidance.

---

## FILE: `sources/virtualization-containers/moby/contrib/otel/otelcol.yaml`

**Purpose**
- OTEL Collector config to receive OTLP traces and export them to Jaeger and Aspire simultaneously.

**Important symbols / configuration**
- Receiver `otlp` enables:
  - gRPC on `0.0.0.0:4317`
  - HTTP on `0.0.0.0:4318` (comment notes Moby currently uses HTTP).
- Exporters:
  - `otlp/jaeger` -> `jaeger:4317`
  - `otlp/aspire` -> `aspire-dashboard:18889`
- Trace pipeline: `receivers: [otlp]`, `exporters: [otlp/jaeger, otlp/aspire]`.

**Dependencies**
- Collector contrib image loading this config.
- Compose service networking for hostnames and target ports.
- Backends must accept OTLP on specified endpoints.

**Integration role**
- Core routing layer translating Moby OTLP ingress into dual-backend exports for comparative or redundant trace inspection.

**Risks / caveats**
- `tls::insecure: true` appears syntactically suspicious (double colon); likely intended as `tls: { insecure: true }` or equivalent. Could break exporter initialization.
- No metrics/logs pipelines configured; traces-only coverage.
- gRPC receiver enabled though current producer path is HTTP; extra surface without clear immediate need.

**Study notes**
- This file is the behavioral center of the stack; if traces are missing in UIs, validate this config and collector startup logs first.


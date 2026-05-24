## CHUNK Notes — `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/CHANGELOG.md` (bytes 0–262144)

### Purpose
- This file is the upstream OpenTelemetry Go release ledger for API/SDK/exporter changes, organized by version and Keep-a-Changelog format.
- In a vendored tree, it is primarily upgrade intelligence: compatibility, breaking behavior, deprecations/removals, security fixes, and migration pointers.

### Important symbols/configuration surfaced in this chunk
- Strong focus on environment-controlled behavior:
  - `OTEL_GO_X_PER_SERIES_START_TIMESTAMPS`, `OTEL_GO_X_OBSERVABILITY` (and rename history from `...SELF_OBSERVABILITY`).
  - OTLP exporter env vars (`OTEL_EXPORTER_OTLP_*`, insecure/TLS/header/proxy/timeout variants).
  - Metric/export timing and cardinality knobs (`OTEL_METRIC_EXPORT_INTERVAL`, `OTEL_METRIC_EXPORT_TIMEOUT`, cardinality-related options/env deprecations).
- Recurring API/config symbols that affect callers:
  - Trace: `TraceFlags` random flag support, `TraceIdRatioBased`, `AlwaysRecord`, `WithNewRoot`, `WithStackTrace`.
  - Metrics: `Enabled` on sync instruments, exemplar/filter/reservoir APIs, temporality selectors, cardinality limit selectors.
  - Logs: `Record` field/method expansions (`EventName`, `Err`), processor `Enabled` lifecycle changes.
  - Resource detection and detectors (`WithService`, `WithHostID`, default/environment detector variants with context).
- Frequent semconv package version introductions (`semconv/vX.Y.Z`) with migration docs per version.

### Dependencies and compatibility signals
- Explicit Go version support churn is tracked release-by-release (e.g., support dropped for Go 1.20 → 1.24 over time; testing added for newer Go).
- Exporter/runtime dependency shifts are documented (e.g., Prometheus client behavior changes, OTLP proto upgrades, gRPC behavior changes).
- Multiple module tracks appear in version headers (e.g., `1.43.0/0.65.0/0.19.0`), reflecting coordinated but distinct module versioning.

### Integration role in this repository
- Acts as a vendor-side source for:
  - Deciding whether/when to bump vendored OTel.
  - Predicting instrumentation/exporter behavior changes that could impact Buildah/container telemetry paths.
  - Preparing migration tasks before dependency refreshes.

### Risks to call out
- Behavioral breaks without type-level breakage:
  - Prometheus exporter scrape-failure behavior changes (`HTTP 500` on invalid translation unless handler opts adjusted).
  - Sampler description/compliance changes and trace-flag propagation semantics.
- Config drift risk:
  - Env var renames/deprecations and option replacements (`WithTranslationStrategy`, cardinality option migrations, processor interface changes).
- Security/robustness implications:
  - HTTP response body size limits added (4 MiB) and stricter endpoint/TLS validation may change failure modes.
- Release quality caveats:
  - Retracted releases (`v0.59.0` prometheus exporter; specific log module retractions) indicate pinning discipline is important.

### Study notes
- For upgrade work, parse this changelog by current vendored version → target version and extract:
  - `Removed`/`Deprecated` entries first.
  - Env var/option renames second.
  - Exporter behavior/error-handling changes third.
- This chunk is partial (chunk 1/2); the reference-link table is truncated at the end, so older-release link mappings likely continue in the next chunk.

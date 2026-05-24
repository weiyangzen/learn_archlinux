### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/CHANGELOG.md` (chunk `00001/00002`)

**Purpose**
- Canonical release history for `go.opentelemetry.io/otel` and related submodules (trace, metric, log, exporters, semconv, bridges).
- Documents API additions, behavior changes, deprecations/removals, bug fixes, security notes, and Go-version support changes.
- Uses Keep-a-Changelog + SemVer conventions, with multi-module version tuples (for stable + experimental modules).

**Important symbols / configuration surfaced in this chunk**
- Version markers: e.g. `1.43.0/0.65.0/0.19.0` indicate coordinated releases across module tracks.
- High-impact env vars repeatedly introduced/changed:
  - `OTEL_GO_X_PER_SERIES_START_TIMESTAMPS`
  - `OTEL_GO_X_OBSERVABILITY` (renamed from self-observability variable)
  - OTLP endpoint/TLS/header/insecure/compression/timeouts (`OTEL_EXPORTER_OTLP_*`)
  - metric/export timing (`OTEL_METRIC_EXPORT_INTERVAL`, `OTEL_METRIC_EXPORT_TIMEOUT`)
  - sampler/span limits (`OTEL_TRACES_SAMPLER*`, `OTEL_SPAN_*`)
- Notable API/options that can affect integration behavior:
  - trace flags/random bit support (`IsRandom`, `WithRandom`)
  - resource detectors (`WithService`, `DefaultWithContext`, `EnvironmentWithContext`)
  - metric cardinality controls (`WithCardinalityLimit`, `WithCardinalityLimitSelector`)
  - exporter options (`WithHTTPClient`, `WithTranslationStrategy`, `WithEndpointURL`, `WithProxy`, etc.)

**Dependencies and compatibility signals**
- Frequent minimum Go version bumps and explicit drops (Go 1.20 → 1.21 → … → 1.25+ in newer entries).
- Upgrades/retractions tied to upstream libs (Prometheus client/common, gRPC, OTLP proto, YAML).
- Multi-module maturity progression: trace/metric stabilized earlier; logs and some exporters show alpha/experimental tracks and staged stabilization.

**Integration role in this vendored tree**
- Acts as the main compatibility map for this vendored OTel snapshot in `skopeo`.
- Helps determine:
  - whether behavior differences are expected after vendoring bumps,
  - whether env/config knobs used by downstream code are supported at this version,
  - whether any deprecations/removals affect local wrappers, exporters, or instrumentation.

**Risks / migration concerns revealed**
- Behavioral breaking changes are sometimes listed under “Fixed/Changed” (not always only under “Removed”).
- Retracted releases exist (e.g., specific module tags), so naive version pinning can select bad artifacts.
- Exporter behavior changed multiple times (Prometheus naming/translation, OTLP error handling/retries/body limits), which can cause runtime surprises without code changes.
- Environment variable renames/deprecations can silently disable intended config.
- Security/perf hardening changes (e.g., HTTP response size limits) may alter failure modes.

**Study notes**
- Use this file with `VERSIONING.md` and module `go.mod` to confirm which submodule versions are actually in use.
- For any planned upgrade, scan changelog by subsystem (`sdk/metric`, `exporters/prometheus`, `otlptracehttp`, etc.) and extract only entries between current and target tags.
- PR numbers in entries are useful breadcrumbs for deeper root-cause investigation when behavior differs.
- This chunk ends mid-reference-link table (`[1.22.0/0.45.0]: https://github.com/op...`), so link section is incomplete in this partial view.

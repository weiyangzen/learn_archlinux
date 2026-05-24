# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/README.md

Source group: `group-034165-7c18115fdde3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/README.md`

- **Purpose**
  - Documents experimental (`x`) features for OTLP trace gRPC exporter (`otlptracegrpc`), especially exporter self-observability.
  - Sets user expectations that these features are pre-stability and may change incompatibly.

- **Important symbols/configuration**
  - Feature flag env var: `OTEL_GO_X_OBSERVABILITY=true` (explicit opt-in).
  - Metrics described when enabled:
  - `otel.sdk.exporter.span.inflight`
  - `otel.sdk.exporter.span.exported`
  - `otel.sdk.exporter.operation.duration`
  - References semantic conventions doc (`v1.37.0`) for metric meaning.

- **Dependencies**
  - Relies on global OpenTelemetry `MeterProvider` behavior.
  - Tied to OpenTelemetry Go stability/versioning policy docs and semantic conventions docs.

- **Integration role**
  - Serves as the contract/guide for consumers and maintainers using internal `x` feature flags.
  - Explains compatibility boundary: experimental features are outside normal stability guarantees.

- **Risks**
  - Backward-incompatible changes can occur even in patch releases.
  - Migration and env-var continuity are not guaranteed when feature becomes stable.

- **Study notes**
  - Treat this as policy + operator-facing behavior reference, not implementation source.
  - Useful anchor for interpreting `internal/x` code semantics and release-risk posture.

---

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/observ.go`

- **Purpose**
  - Declares the concrete experimental feature flag `Observability` for exporter metrics.

- **Important symbols/configuration**
  - `var Observability = newFeature([]string{"OBSERVABILITY"}, parseFn)`
  - Parse function enables only when value case-insensitively equals `"true"` via `strings.EqualFold`.
  - Returns original string + `true` on success; otherwise `""` + `false`.

- **Dependencies**
  - Internal dependency on generic constructor `newFeature` from `x.go`.
  - Standard library dependency: `strings`.

- **Integration role**
  - Binds policy-level env var (`OTEL_GO_X_OBSERVABILITY`) to runtime enablement check.
  - Central feature toggle likely consumed by exporter code paths that emit SDK/exporter metrics.

- **Risks**
  - Strict parser accepts only `"true"` (case-insensitive); values like `"1"`/`"yes"` do not enable.
  - Since it stores raw matched value, downstream should not assume normalized canonical value.

- **Study notes**
  - Good entry point for tracing where observability instrumentation is conditionally activated.
  - Confirms feature gate behavior is binary (enabled/disabled), not multi-valued config.

---

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/x.go`

- **Purpose**
  - Provides generic feature-flag framework for experimental exporter features via environment variables.
  - Generated code (`gotmpl`), shared pattern source indicated by template path comment.

- **Important symbols/configuration**
  - `type Feature[T any]` with:
  - `keys []string` (env var names)
  - `parse func(v string) (T, bool)` (typed parser + enablement decision)
  - `newFeature(...)` prefixes suffixes with `OTEL_GO_X_`.
  - `Keys()` exposes accepted env vars.
  - `Lookup()`:
  - Reads env vars in order.
  - Ignores empty values (spec-aligned behavior: empty == unset).
  - Parses first non-empty value found.
  - `Enabled()` is `Lookup` boolean projection.

- **Dependencies**
  - Standard library: `os.Getenv`.
  - Spec dependency noted in comment for empty-value parsing semantics.

- **Integration role**
  - Core mechanism used by individual flags (like `Observability`) to standardize env parsing and gating.
  - Encapsulates policy details (prefixing + empty handling) so feature definitions stay minimal.

- **Risks**
  - First non-empty key wins; ordering matters if multiple aliases are ever added.
  - Parse failure on set-but-invalid value results in disabled (`ok=false`), which may be non-obvious operationally.
  - Generated file warning implies edits should be done at template source, not here.

- **Study notes**
  - Generic `Feature[T]` supports future non-bool typed experimental configs.
  - For debugging, inspect `Keys()` and `Lookup()` behavior before tracing higher-level exporter logic.


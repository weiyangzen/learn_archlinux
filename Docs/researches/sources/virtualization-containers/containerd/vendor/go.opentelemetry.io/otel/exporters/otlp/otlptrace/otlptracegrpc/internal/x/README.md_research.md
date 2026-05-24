# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/README.md

Source group: `group-029063-d1f104923875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/README.md`

- **Purpose**
  - Documents experimental (`x`) features for the `otlptracegrpc` exporter, especially exporter self-observability.
  - Defines stability expectations: these features are outside normal OpenTelemetry Go stability guarantees.

- **Important symbols/configuration**
  - Feature flag: `OTEL_GO_X_OBSERVABILITY=true` (string `"true"` case-insensitive per code).
  - Metrics advertised when enabled:
    - `otel.sdk.exporter.span.inflight`
    - `otel.sdk.exporter.span.exported`
    - `otel.sdk.exporter.operation.duration`
  - References semantic conventions doc (`v1.37.0`) for metric meanings.

- **Dependencies**
  - Conceptual dependency on global OpenTelemetry `MeterProvider`.
  - Policy linkage to project `VERSIONING.md` and OTel semantic conventions spec.

- **Integration role**
  - Serves as the contract/explanation layer for users and maintainers of `internal/x` feature flags.
  - Aligns runtime behavior (env-var gating) with documented opt-in and instability warnings.

- **Risks**
  - Explicit backward-incompatible changes allowed, including patch releases.
  - No guarantee experimental env vars remain valid after feature promotion.

- **Study notes**
  - Treat this as “opt-in preview” behavior, not long-term API surface.
  - Migration guidance is expected only when/if feature becomes stable (via changelog).

---

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/observ.go`

- **Purpose**
  - Declares the concrete experimental flag `Observability` for exporter observability metrics.

- **Important symbols/configuration**
  - `var Observability = newFeature([]string{"OBSERVABILITY"}, parseFn)`
  - Parse logic accepts only case-insensitive `"true"` (`strings.EqualFold(v, "true")`).
  - Any other non-empty value is treated as disabled (`"", false`).

- **Dependencies**
  - Internal dependency on generic feature constructor `newFeature` from `x.go`.
  - Standard library dependency: `strings`.

- **Integration role**
  - Bridges env-var configuration (`OTEL_GO_X_OBSERVABILITY`) into typed feature checks (`Lookup`/`Enabled`) used by exporter runtime logic elsewhere.

- **Risks**
  - Strict parser: values like `"1"`, `"yes"`, `"on"` won’t enable feature; potential operator confusion.
  - Returns raw `v` when true, but value content is effectively boolean-gated; typed value is not semantically rich.

- **Study notes**
  - This file defines policy for acceptable flag values; operational docs should match this exact parser behavior.

---

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/x/x.go`

- **Purpose**
  - Provides generic infrastructure for experimental feature flags via env vars (`Feature[T]`).

- **Important symbols/configuration**
  - `type Feature[T any]` with:
    - `keys []string`
    - `parse func(string) (T, bool)`
  - `newFeature(...)` prefixes suffixes with `OTEL_GO_X_`.
  - `Lookup()`:
    - Iterates configured keys.
    - Uses `os.Getenv`.
    - Ignores empty env values (treats as unset), matching linked OTel env-var parsing rule.
  - `Enabled()` is `Lookup` success-only check.

- **Dependencies**
  - Standard library: `os`.
  - Generated source (`gotmpl`) from shared template; should not be hand-edited.

- **Integration role**
  - Centralized reusable mechanism for all `internal/x` experimental toggles in this exporter package.
  - Enforces consistent key naming, parsing, and enablement semantics across features.

- **Risks**
  - `Keys()` returns underlying slice directly; callers could mutate it and alter behavior.
  - Multiple keys supported structurally, but current constructor just maps suffix list; precedence is first non-empty key in order.
  - Generated file warning means local edits can be lost on regeneration.

- **Study notes**
  - Empty-string handling is intentionally spec-aligned and important for container/env injection edge cases.
  - The generic `Feature[T]` shape allows future flags to carry typed payloads, not only booleans.


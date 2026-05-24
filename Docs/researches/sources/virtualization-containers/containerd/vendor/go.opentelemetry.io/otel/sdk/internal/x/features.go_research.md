# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/internal/x/features.go

Source group: `group-029081-8b1be125e729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/internal/x/README.md`

- **Purpose**: Documents OpenTelemetry Go SDK experimental feature policy and user-facing enablement via env vars.
- **Important symbols/configuration**:
  - `OTEL_GO_X_RESOURCE=true` enables experimental resource semantic conventions in resource detectors.
  - Any non-`"true"` value is ignored; unsetting disables.
  - Experimental features are explicitly outside normal SDK stability/versioning guarantees.
- **Dependencies**:
  - References OpenTelemetry semantic conventions docs and `sdk/resource#Detector`.
  - References SDK versioning policy (`../../../VERSIONING.md`).
- **Integration role**:
  - Serves as operator/developer contract for opting into unstable SDK behavior.
  - Sets expectations for migration/deprecation when features become stable.
- **Risks**:
  - Documentation currently lists only `Resource`; code includes additional flags (potential doc drift).
  - Users may treat flags as stable despite explicit warning about patch-level breaking changes.
- **Study notes**:
  - Track changelog when enabling `OTEL_GO_X_*` flags; migration path is promised only at stabilization.
  - TODO in doc indicates incomplete detector-attribute mapping.

---

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/internal/x/features.go`

- **Purpose**: Declares concrete experimental feature flags as typed `Feature[T]` values.
- **Important symbols/configuration**:
  - `Resource` (`Feature[string]`): accepts case-insensitive `"true"` via `OTEL_GO_X_RESOURCE`.
  - `Observability` (`Feature[string]`): accepts `"true"` via `OTEL_GO_X_OBSERVABILITY` and legacy/alias `OTEL_GO_X_SELF_OBSERVABILITY`.
  - `PerSeriesStartTimestamps` (`Feature[bool]`): accepts `"true"` via `OTEL_GO_X_PER_SERIES_START_TIMESTAMPS`.
  - Uses `strings.EqualFold` for case-insensitive parsing.
- **Dependencies**:
  - Internal dependency on `newFeature` from `x.go`.
  - Standard library `strings`.
- **Integration role**:
  - Central registry of SDK experimental toggles consumed by other SDK subsystems.
  - Encodes accepted env-var names and parse logic per feature.
- **Risks**:
  - Return-type inconsistency (`string` for some flags, `bool` for others) can complicate call sites and consistency expectations.
  - Invalid non-empty values silently disable (`ok=false`) rather than erroring; misconfig may go unnoticed.
- **Study notes**:
  - Multi-key support for `Observability` implies backward-compatibility bridge.
  - Value payload for `Resource`/`Observability` is currently only meaningful as enablement signal.

---

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/internal/x/x.go`

- **Purpose**: Provides generic feature-flag framework (`Feature[T]`) backed by environment variables.
- **Important symbols/configuration**:
  - `Feature[T]` fields: `keys []string`, `parse func(string) (T, bool)`.
  - `newFeature`: prefixes suffixes with `OTEL_GO_X_`.
  - `Lookup`: checks keys in order; first non-empty env value is parsed.
  - Empty env value treated as unset (aligned with OTel spec comment).
  - `Enabled`: convenience wrapper over `Lookup`.
- **Dependencies**:
  - Standard library `os`.
  - Generated file (`gotmpl`) from shared template (`internal/shared/x/x.go.tmpl`).
- **Integration role**:
  - Shared low-level mechanism used by `features.go` feature declarations.
  - Standardizes env parsing and key construction across experimental flags.
- **Risks**:
  - Precedence is positional: if multiple keys are set, first key in `keys` wins silently.
  - No diagnostics on parse failure; operational debugging may require external validation/logging.
  - Generated source warning means direct edits will be overwritten.
- **Study notes**:
  - Generic design allows typed feature values beyond booleans.
  - Spec-aligned empty-value handling is an intentional compatibility detail.


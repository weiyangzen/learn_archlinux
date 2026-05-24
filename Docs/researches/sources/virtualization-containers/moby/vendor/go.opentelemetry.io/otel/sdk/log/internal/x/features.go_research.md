# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/log/internal/x/features.go

Source group: `group-034189-7fc3d7c0a230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/log/internal/x/README.md`
- **Purpose**: Defines the Logs SDK’s experimental-feature policy and documents the current opt-in feature (`Observability`).
- **Important config/symbols**: Environment variable `OTEL_GO_X_OBSERVABILITY=true` enables self-observability metrics; documented metric includes `otel.sdk.log.created`.
- **Dependencies**: Relies on OpenTelemetry global `MeterProvider` behavior and semantic-conventions doc (`sdk-metrics.md` v1.36.0) for metric meaning.
- **Integration role**: Serves as contract/documentation for consumers and maintainers of `sdk/log/internal/x`; explains that feature flags are pre-stability and may break across releases.
- **Risks**: Explicit backward-incompatible change risk, including patch versions; env var names/behavior are not guaranteed to survive stabilization.
- **Study notes**: Treat this as policy guidance for vendored code audits: experimental flags are intentionally unstable and should not be assumed safe for long-term config compatibility.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/log/internal/x/features.go`
- **Purpose**: Declares concrete experimental flags for the Logs SDK, currently `Observability`.
- **Important symbols/configuration**:  
  - `var Observability = newFeature([...], parser)`  
  - Accepts keys with suffixes `OBSERVABILITY` and `SELF_OBSERVABILITY` (both rooted under `OTEL_GO_X_` by helper logic).  
  - Parser enables only when value equals `"true"` case-insensitively (`strings.EqualFold`).
- **Dependencies**: Internal dependency on `newFeature` generic helper from `x.go`; standard library dependency `strings`.
- **Integration role**: Central registry point for log-SDK experimental toggles; downstream code can call `Observability.Enabled()` / `Lookup()` for runtime gating.
- **Risks**: Strict boolean parsing means values like `1`, `yes`, `on` do not enable; dual-key support may create precedence ambiguity when both keys are set (resolved by key order in construction).
- **Study notes**: Alias support (`SELF_OBSERVABILITY`) suggests migration/backward compatibility intent within experimental scope.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/log/internal/x/x.go`
- **Purpose**: Provides generic feature-flag infrastructure (`Feature[T]`) for experimental env-var controls.
- **Important symbols/configuration**:  
  - `type Feature[T any]` with `keys []string` and `parse func(string) (T, bool)`.  
  - `newFeature` prefixes suffixes with constant `OTEL_GO_X_`.  
  - `Lookup()` scans keys in order, ignores empty env values (spec-compliant), parses first non-empty match.  
  - `Enabled()` is a boolean convenience wrapper around `Lookup()`.
- **Dependencies**: Standard library `os` for env access; generated from template (`internal/shared/x/x.go.tmpl`), so edits should occur upstream in template, not this file.
- **Integration role**: Shared runtime mechanism that all experimental log SDK flags use; decouples key discovery and typed parsing from feature-specific declarations.
- **Risks**: First-non-empty key wins, so conflicting aliases can silently prefer one key; parse failure on set-but-invalid value yields disabled state, which may hide misconfiguration unless externally validated/logged.
- **Study notes**: Generic design (`Feature[T]`) supports non-boolean experimental settings in future, but current usage appears boolean-gated.


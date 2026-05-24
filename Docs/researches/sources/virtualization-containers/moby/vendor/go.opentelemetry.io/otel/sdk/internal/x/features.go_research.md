# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/internal/x/features.go

Source group: `group-034186-38909b1db812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/internal/x/README.md`

**Purpose**
- Defines the contract for OpenTelemetry Go SDK experimental features under `internal/x`.
- Explains that these features are pre-stabilization, opt-in, and outside normal compatibility guarantees.

**Important symbols / configuration**
- Environment flag documented: `OTEL_GO_X_RESOURCE=true` (case-insensitive `true`).
- Feature category documented here: experimental resource semantic conventions from detectors.
- Stability policy pointer: `../../../VERSIONING.md` and migration expectation via changelog when promoted.

**Dependencies**
- Spec/docs references:
  - OpenTelemetry resource semantic conventions
  - SDK env-var parsing/stability policy context
  - Resource detector docs (`sdk/resource#Detector`)

**Integration role**
- User/operator-facing guidance for enabling/disabling experimental behavior without code changes.
- Serves as policy boundary: experimental flags can break even in patch releases.

**Risks**
- Backward-incompatible behavior is explicitly allowed.
- README appears narrower than code (only Resource documented here; code includes other flags), which can create documentation drift/confusion.
- `TODO` indicates incomplete detector-attribute mapping documentation.

**Study notes**
- Treat this file as governance + opt-in instructions, not full source of truth for all available feature flags.
- Cross-check against `features.go` for actual currently exposed flags.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/internal/x/features.go`

**Purpose**
- Declares concrete experimental feature flags and their parsing semantics for the SDK.

**Important symbols / configuration**
- `var Resource = newFeature([]string{"RESOURCE"}, parseTrueString)`
  - Enables when `OTEL_GO_X_RESOURCE` is case-insensitive `"true"`.
  - Returns original string value as typed payload (`Feature[string]` behavior).
- `var Observability = newFeature([]string{"OBSERVABILITY", "SELF_OBSERVABILITY"}, parseTrueString)`
  - Supports two env keys: `OTEL_GO_X_OBSERVABILITY` and legacy/alternate `OTEL_GO_X_SELF_OBSERVABILITY`.
- `var PerSeriesStartTimestamps = newFeature([]string{"PER_SERIES_START_TIMESTAMPS"}, parseTrueBool)`
  - Typed as boolean payload (`Feature[bool]`), true only for case-insensitive `"true"`.

**Dependencies**
- Local generic constructor: `newFeature` (from `x.go`).
- Standard lib: `strings.EqualFold` for case-insensitive matching.

**Integration role**
- Central registry of known experimental toggles consumed by SDK internals.
- Encodes aliasing/migration support (`OBSERVABILITY` + `SELF_OBSERVABILITY`) and type choice per feature.

**Risks**
- Strict parser: only `"true"` enables; values like `"1"`/`"yes"` ignored.
- Mixed value types across features (`string` vs `bool`) can complicate uniform handling by callers.
- Multi-key precedence depends on key order; first non-empty key wins (defined by `newFeature` + `Lookup` logic).

**Study notes**
- Alias support is a migration signal; watch changelogs for eventual deprecation/removal.
- For auditing behavior, inspect call sites of each exported `var` to see how payload value vs `Enabled()` is used.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/internal/x/x.go`

**Purpose**
- Provides generic infrastructure for experimental feature flags (`Feature[T]`) and env-var lookup/parsing.

**Important symbols / configuration**
- `type Feature[T any]`:
  - `keys []string`
  - `parse func(string) (T, bool)` where `bool` means “enabled/valid”.
- `newFeature(...)`:
  - Prefixes all suffixes with `OTEL_GO_X_`.
- `Keys() []string`:
  - Exposes accepted env var names.
- `Lookup() (T, bool)`:
  - Iterates keys in order.
  - Uses `os.Getenv`.
  - Empty value treated as unset (spec-aligned comment).
  - First non-empty env value is parsed; returns parse result directly.
- `Enabled() bool`:
  - Wrapper over `Lookup` success flag.

**Dependencies**
- Standard lib `os`.
- Generated file from template (`internal/shared/x/x.go.tmpl`), indicating upstream codegen flow.

**Integration role**
- Shared feature-flag runtime used by `features.go` declarations.
- Encapsulates OpenTelemetry env-var interpretation rule for empty values.

**Risks**
- First non-empty key short-circuit means a malformed higher-priority alias can suppress a valid lower-priority alias.
- Because file is generated, local edits are non-durable unless template is changed upstream.
- Internal package scope (`internal/x`) limits direct external usage; behavior is primarily SDK-internal and may change rapidly.

**Study notes**
- Key behavioral contract is in `Lookup`: order-sensitive, empty-as-unset, parse-gated enablement.
- For regressions, verify template source and generation pipeline, not only this generated artifact.


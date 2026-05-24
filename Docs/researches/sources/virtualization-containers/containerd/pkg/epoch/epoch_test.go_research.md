# Research: sources/virtualization-containers/containerd/pkg/epoch/epoch_test.go

Source group: `group-028515-512041133c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/epoch/context.go`

**Purpose**
- Provides context-scoped propagation of a `SOURCE_DATE_EPOCH` timestamp (`*time.Time`) so callers can pass deterministic build time through call chains without relying on process env lookup.

**Important symbols / configuration**
- `type epochKey struct{}`: unexported context key type to avoid collisions.
- `WithSourceDateEpoch(ctx, tm)`: stores `*time.Time` in context.
- `FromContext(ctx)`: retrieves `*time.Time`; explicitly does not read environment variables.

**Dependencies**
- Standard library only: `context`, `time`.

**Integration role**
- Acts as an in-process override/transport layer for epoch data.
- Complements env-based helpers in `epoch.go`; higher layers can decide precedence (context first vs env first).

**Risks**
- `FromContext` uses `v.(*time.Time)` unchecked; panic if another package writes same key with wrong type (unlikely due unexported key, but possible via unsafe misuse/tests).
- Pointer semantics mean mutable `time.Time` could be shared if caller mutates pointed value later.

**Study notes**
- Explicit separation from env fallback is intentional for deterministic dependency injection and testability.
- Good pattern for avoiding global state in concurrent code paths.

---

## `sources/virtualization-containers/containerd/pkg/epoch/epoch.go`

**Purpose**
- Encapsulates parsing, reading, setting, and unsetting `SOURCE_DATE_EPOCH` per reproducible-builds convention.

**Important symbols / configuration**
- `const SourceDateEpochEnv = "SOURCE_DATE_EPOCH"`.
- `SourceDateEpoch()`: reads env, returns `nil,nil` when missing/empty.
- `ParseSourceDateEpoch(string)`: strict parse of Unix seconds string to UTC `time.Time`.
- `SetSourceDateEpoch(time.Time)`: writes Unix seconds to env.
- `UnsetSourceDateEpoch()`: clears env.

**Dependencies**
- Standard library: `os`, `strconv`, `time`, `fmt`.

**Integration role**
- Boundary layer between containerd logic and process environment.
- Centralizes error messaging and format expectations for upstream callers/tests.

**Risks**
- Global env mutation (`Set*`/`Unset*`) is process-wide; can race or interfere across concurrent tests/components.
- Ignores errors from `os.Setenv`/`os.Unsetenv`; failures are silently dropped.
- No bounds/semantic validation beyond integer parse (negative epochs accepted by design via `time.Unix`).

**Study notes**
- UTC normalization (`time.Unix(...).UTC()`) ensures timezone-independent reproducibility behavior.
- Missing or empty env treated as non-error, simplifying optional usage.

---

## `sources/virtualization-containers/containerd/pkg/epoch/epoch_test.go`

**Purpose**
- Verifies env handling and parsing behavior for normal, empty, missing, and invalid `SOURCE_DATE_EPOCH` cases.

**Important symbols / configuration**
- `TestSourceDateEpoch` with subtests:
  - `WithoutSourceDateEpoch`
  - `WithEmptySourceDateEpoch`
  - `WithSourceDateEpoch`
  - `WithInvalidSourceDateEpoch`
- Uses `testify/require` for assertions.
- Includes pre-test env cleanup and Go env test workaround (`t.Setenv(..., "")` then `os.Unsetenv(...)`).

**Dependencies**
- Stdlib: `testing`, `os`, `time`, `fmt`.
- External: `github.com/stretchr/testify/require`.

**Integration role**
- Locks API contracts:
  - unset/empty env -> `(nil, nil)`
  - empty string parse -> error
  - valid Unix timestamp round-trips
  - invalid strings return clear errors

**Risks**
- Test mutates global env; mitigated with `t.Setenv`/cleanup, but still sensitive in highly parallelized/shared-process contexts.
- Does not test `context.go` behavior (gap in package coverage).

**Study notes**
- Good distinction tested between `SourceDateEpoch` permissive empty handling and `ParseSourceDateEpoch` strict input validation.
- Error message assertions enforce stable diagnostics important for callers/logging.


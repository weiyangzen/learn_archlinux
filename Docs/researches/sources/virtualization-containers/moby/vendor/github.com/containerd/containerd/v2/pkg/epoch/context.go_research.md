# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/epoch/context.go

Source group: `group-033183-5031e26319b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/epoch/context.go`

**Purpose**
- Provides context-scoped transport for a reproducible-build timestamp (`*time.Time`) within the `epoch` package.

**Important symbols / configuration**
- `type epochKey struct{}`: unexported key type to avoid context key collisions.
- `WithSourceDateEpoch(ctx context.Context, tm *time.Time) context.Context`: stores epoch pointer in context.
- `FromContext(ctx context.Context) *time.Time`: retrieves stored epoch pointer; returns `nil` if absent.
- Explicit behavior note: `FromContext` does **not** read `SOURCE_DATE_EPOCH` env var.

**Dependencies**
- Standard library only: `context`, `time`.

**Integration role**
- Lets higher layers pass an epoch through call chains without relying on process-global env state.
- Complements `epoch.go` by separating runtime propagation (context) from env parsing.

**Risks / caveats**
- `FromContext` does a direct type assertion `v.(*time.Time)`; panic possible if wrong type is inserted under same key (unlikely externally due to unexported key).
- Stores a pointer, so caller-controlled mutation of referenced `time.Time` after insertion can affect consumers.

**Study notes**
- Design intentionally minimal and explicit: absence in context is distinct from env fallback logic.
- Useful in tests and multi-request processes where per-request epoch should differ.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/epoch/epoch.go`

**Purpose**
- Implements `SOURCE_DATE_EPOCH` utilities for reproducible builds: read, parse, set, and unset.

**Important symbols / configuration**
- `const SourceDateEpochEnv = "SOURCE_DATE_EPOCH"`.
- `SourceDateEpoch() (*time.Time, error)`:
  - `nil, nil` when env missing/empty.
  - wraps parse failures with env-specific error context.
- `ParseSourceDateEpoch(sourceDateEpoch string) (*time.Time, error)`:
  - requires non-empty decimal integer.
  - converts Unix seconds to UTC `time.Time`.
- `SetSourceDateEpoch(tm time.Time)`: writes `tm.Unix()` to env.
- `UnsetSourceDateEpoch()`: removes env var.

**Dependencies**
- Standard library: `fmt`, `os`, `strconv`, `time`.

**Integration role**
- Centralizes env interaction for reproducibility timestamp handling.
- Likely used by build/export paths and can feed context propagation via `context.go`.

**Risks / caveats**
- `SetSourceDateEpoch` / `UnsetSourceDateEpoch` ignore errors from `os.Setenv`/`os.Unsetenv`; failures are silent.
- Empty env value is treated same as unset (`nil, nil`), which may hide misconfiguration if caller expects strictness.
- Uses Unix **seconds** precision only (by spec expectation), dropping sub-second detail.

**Study notes**
- Error wrapping in `SourceDateEpoch` improves caller diagnostics versus calling parser directly.
- UTC normalization ensures deterministic timezone-independent behavior.


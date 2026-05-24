# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/errorinfo/errorinfo.go

Source group: `group-032869-c219c2261751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/errorinfo/doc.go`

- **Purpose**: Package declaration stub for `errorinfo` with Go version gating.
- **Important symbols/configuration**:
  - Build tags: `//go:build go1.18` and `// +build go1.18` restrict compilation to Go 1.18+.
  - Declares package `errorinfo`.
- **Dependencies**: None in this file.
- **Integration role**: Establishes package presence/documentation entry point in vendored Azure SDK internals.
- **Risks**:
  - Build exclusion on older Go toolchains; package unavailable if version constraint is unmet.
- **Study notes**:
  - No API logic here; real behavior is implemented in companion files (notably `errorinfo.go`).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/errorinfo/errorinfo.go`

- **Purpose**: Defines a marker-based error wrapper to classify errors as non-retriable for retry policy logic.
- **Important symbols/configuration**:
  - `type NonRetriable interface { error; NonRetriable() }`: marker interface used via `errors.As`.
  - `func NonRetriableError(err error) error`: idempotently wraps an error as non-retriable unless already marked in chain.
  - `type nonRetriableError struct { error }`: wrapper embedding `error`.
  - Methods:
    - `Error()` forwards message.
    - `NonRetriable()` marker method (no runtime behavior).
    - `Unwrap()` preserves chain compatibility.
  - Same Go 1.18 build tags as above.
- **Dependencies**:
  - Standard library `errors` (for `errors.As` chain inspection).
- **Integration role**:
  - Intended to be consumed by Azure SDK retry policy internals: once marked, retries should be skipped.
  - Wrapper preserves original error chain, so other classifiers/loggers can still inspect root causes.
- **Risks**:
  - `NonRetriableError(nil)` would create a wrapper with nil embedded error; subsequent `Error()` call can panic (`nil` dereference). Safe usage assumes non-nil input.
  - Marker is semantic only; behavior depends on retry policy honoring `NonRetriable` via `errors.As`.
- **Study notes**:
  - Pattern is a lightweight classification approach: avoids custom error codes and keeps compatibility with Go error unwrapping.
  - Idempotent wrapping avoids deep redundant wrappers when called multiple times.


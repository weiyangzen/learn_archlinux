# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/alias/alias_purego.go

Source group: `group-037598-8784a0c83d60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/alias/alias.go`
- **Purpose**: Provides byte-slice alias/overlap checks for non-`purego` builds, used to enforce crypto APIs’ no-inexact-overlap requirements.
- **Important symbols/configuration**:
  - `//go:build !purego`: selects this `unsafe`-based implementation.
  - `AnyOverlap(x, y []byte) bool`: interval-style address-range overlap test over slice `[0:len]`.
  - `InexactOverlap(x, y []byte) bool`: returns `false` for empty slices and for identical starting pointer (`&x[0] == &y[0]`), otherwise defers to `AnyOverlap`.
- **Dependencies**: `unsafe` only.
- **Integration role**: Internal utility in vendored `golang.org/x/crypto`; intended to be called by cipher/hash code paths that must reject partially overlapping buffers.
- **Risks/edge cases**:
  - Relies on pointer-address ordering semantics and current runtime memory model details.
  - Must guard zero-length slices before `&x[0]`/`&y[0]` to avoid panic (done correctly).
  - `InexactOverlap` intentionally treats exact same base pointer as acceptable; callers must understand this contract.
- **Study notes**:
  - `AnyOverlap` detects any shared byte, not alignment/correspondence.
  - `InexactOverlap` is the policy function for crypto interface compliance, not a generic alias predicate.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/alias/alias_purego.go`
- **Purpose**: Same aliasing API for `purego` environments where `unsafe`/cgo are restricted.
- **Important symbols/configuration**:
  - `//go:build purego`: build-tag alternate implementation.
  - `AnyOverlap` uses `reflect.ValueOf(&x[i]).Pointer()` address comparisons.
  - `InexactOverlap` logic is identical to non-`purego`.
- **Dependencies**: `reflect` only (explicitly avoids `unsafe`).
- **Integration role**: Drop-in behavioral equivalent so internal crypto overlap checks still work in restricted runtimes (e.g., App Engine standard-style constraints mentioned in comments).
- **Risks/edge cases**:
  - Potential performance overhead vs `unsafe` path due to repeated `reflect.ValueOf(...).Pointer()` calls.
  - Same pointer-ordering/runtime-assumption caveats as the non-`purego` variant.
  - Correctly avoids out-of-bounds pointer-taking on empty slices.
- **Study notes**:
  - This file exists for portability/compliance, not new semantics.
  - Comparing both files confirms API-level consistency across build modes.


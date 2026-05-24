# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/alias/alias_purego.go

Source group: `group-028069-54e0ec0500e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/alias/alias.go`

### Purpose
Implements fast byte-slice memory alias checks for non-`purego` builds, used by crypto code to reject unsafe overlapping input/output buffers.

### Important symbols / configuration
- `//go:build !purego`: selects this `unsafe`-based implementation for normal native builds.
- `AnyOverlap(x, y []byte) bool`:
  - Returns true if the address ranges of `x` and `y` intersect at all.
  - Ignores capacity/underlying array beyond `len`.
- `InexactOverlap(x, y []byte) bool`:
  - Returns false for empty slices or exact same starting pointer (`&x[0] == &y[0]`).
  - Otherwise delegates to `AnyOverlap`, detecting non-corresponding overlap.

### Dependencies
- `unsafe` for direct pointer-to-`uintptr` comparisons.
- No external package coupling beyond callers in `x/crypto` internals.

### Integration role
Provides a low-level invariant check used by cryptographic primitives/interfaces (AEAD/Block/Stream-style APIs) to prevent undefined or insecure behavior when src/dst buffers partially overlap.

### Risks
- Relies on pointer arithmetic assumptions; correctness depends on Go slice backing memory layout guarantees.
- Easy to misuse semantically: `AnyOverlap` vs `InexactOverlap` have different policy meaning.
- Internal package vendored copy can drift from upstream fixes.

### Study notes
- Key behavior: exact same start pointer is treated as acceptable by `InexactOverlap`, but partial shifted overlap is not.
- Useful mental model: compares `[start,end]` byte address intervals.

---

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/alias/alias_purego.go`

### Purpose
Provides the same alias-detection API for `purego` environments where `unsafe` is not allowed (e.g., restricted runtimes).

### Important symbols / configuration
- `//go:build purego`: selected when building with pure Go constraints.
- `AnyOverlap(x, y []byte) bool`:
  - Same interval-overlap logic as non-purego version.
  - Uses `reflect.ValueOf(...).Pointer()` instead of `unsafe.Pointer`.
- `InexactOverlap(x, y []byte) bool`:
  - Same semantics as non-purego version: empty or same-start slices are non-inexact overlap.

### Dependencies
- `reflect` instead of `unsafe`.
- API-compatible twin of `alias.go`.

### Integration role
Ensures crypto overlap safety checks remain available under restricted build targets without changing caller code paths.

### Risks
- Reflection-based pointer retrieval is slower than `unsafe` path.
- Must stay behaviorally identical to `alias.go`; divergence would create build-tag-dependent crypto behavior.
- Same semantic misuse risk between exact and inexact overlap checks.

### Study notes
- This file is a compatibility fallback, not a different algorithm.
- When auditing bugs, compare both files together to confirm parity across build tags.


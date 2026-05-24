# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/alias/alias_purego.go

Source group: `group-034245-5b0a6248a342`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/alias/alias.go`

- **Purpose**
  - Non-`purego` implementation of byte-slice alias detection for `golang.org/x/crypto/internal/alias`.
  - Provides overlap checks used by crypto code to enforce safe buffer usage (especially src/dst overlap rules).

- **Important symbols / configuration**
  - Build tag: `//go:build !purego` (default fast path).
  - `AnyOverlap(x, y []byte) bool`
    - Returns true if the address ranges of non-empty `x` and `y` intersect at all.
  - `InexactOverlap(x, y []byte) bool`
    - Returns false for empty slices or same starting element (`&x[0] == &y[0]`), otherwise delegates to `AnyOverlap`.
    - Encodes crypto rule: exact same-start alias can be allowed; shifted/partial overlap is unsafe.

- **Dependencies**
  - `unsafe` only (`unsafe.Pointer` + `uintptr` address arithmetic/comparison).

- **Integration role**
  - Internal helper package, typically consumed by cipher/AEAD/block/stream implementations in `x/crypto` (vendored into Moby).
  - Centralizes overlap policy so crypto primitives can consistently reject invalid in-place buffer layouts.

- **Risks / edge cases**
  - Relies on pointer-address ordering comparisons; low-level and runtime-assumption-heavy by design.
  - Correctness depends on contiguous slice backing storage semantics.
  - Guards on `len > 0` avoid panics from indexing `x[0]`/`y[0]`.

- **Study notes**
  - Key semantic distinction: “any overlap” vs “inexact overlap.”
  - `InexactOverlap` is the API most relevant to cipher interface contract checks.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/alias/alias_purego.go`

- **Purpose**
  - `purego` fallback variant of the same alias logic when `unsafe`/cgo-style capabilities are restricted.

- **Important symbols / configuration**
  - Build tag: `//go:build purego`.
  - Implements identical exported behavior:
    - `AnyOverlap`
    - `InexactOverlap`
  - Uses `reflect.ValueOf(&x[i]).Pointer()` for address extraction instead of `unsafe`.

- **Dependencies**
  - `reflect` only (no `unsafe`).

- **Integration role**
  - Drop-in behavioral equivalent for constrained environments (comment mentions Google App Engine standard constraints).
  - Ensures the same crypto overlap safety checks remain available across build targets.

- **Risks / edge cases**
  - More reflective/indirect path may be slower than `unsafe` variant.
  - Same logical caveats as main variant regarding address-range reasoning.
  - Same zero-length guard pattern prevents panics.

- **Study notes**
  - This file demonstrates portability strategy via build tags while preserving API/semantics.
  - Good example of “same contract, different low-level mechanism” for restricted runtimes.


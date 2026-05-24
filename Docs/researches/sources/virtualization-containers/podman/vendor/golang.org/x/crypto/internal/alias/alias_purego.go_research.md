# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/alias/alias_purego.go

Source group: `group-035799-3f8cd20b6489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/alias/alias.go`
- **Purpose**: Non-`purego` implementation of byte-slice alias detection for crypto safety checks, using pointer math via `unsafe`.
- **Important symbols/configuration**: `//go:build !purego`; `AnyOverlap(x, y []byte) bool`; `InexactOverlap(x, y []byte) bool`.
- **How it works**: Treats each slice as an address interval `[&s[0], &s[len-1]]` and checks interval intersection. `InexactOverlap` excludes empty slices and exact same start pointer (`&x[0] == &y[0]`), then defers to `AnyOverlap`.
- **Dependencies**: Standard library `unsafe` only.
- **Integration role**: Internal helper used by `golang.org/x/crypto` code paths that must reject unsafe in-place overlap patterns (notably cipher/AEAD-style buffer rules).
- **Risks/edge cases**: Relies on low-level pointer conversions and assumptions about contiguous slice backing storage; must keep len checks before indexing `x[0]`/`y[0]` to avoid panic. Semantics intentionally ignore capacity/bytes beyond `len`.
- **Study notes**: Key semantic distinction is “any overlap” vs “non-corresponding overlap”; the latter permits exact same starting slice as non-overlap for API contract compatibility.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/alias/alias_purego.go`
- **Purpose**: `purego` fallback of the same alias checks for environments where `unsafe`/cgo usage is restricted.
- **Important symbols/configuration**: `//go:build purego`; same exported functions and signatures as non-purego file.
- **How it works**: Replaces `unsafe.Pointer` address extraction with `reflect.ValueOf(&x[i]).Pointer()` and performs the same interval-overlap logic.
- **Dependencies**: Standard library `reflect`.
- **Integration role**: Build-tag-selected drop-in equivalent that preserves behavior across restricted runtimes (the file comment mentions Google App Engine standard constraints).
- **Risks/edge cases**: More reflection overhead than unsafe path; same requirement to guard zero-length before indexing; correctness depends on identical overlap semantics across both build variants.
- **Study notes**: This file pair is a portability split: identical API/logic shape, different pointer-access mechanism selected entirely by build tags.


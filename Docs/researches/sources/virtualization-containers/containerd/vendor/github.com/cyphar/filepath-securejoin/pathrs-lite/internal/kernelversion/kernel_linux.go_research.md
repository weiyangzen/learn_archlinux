# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-028841-e24b8cd44b1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

**Purpose**
- Linux-only kernel version utility for `pathrs-lite` internals: parse the running kernel release and answer “is host kernel >= required version?” checks.
- Designed for feature gating where probing behavior directly is hard or unreliable on backported kernels.

**Important symbols / behavior**
- `type KernelVersion []uint64`: numeric components of a kernel release, with `String()` emitting dot-separated numbers.
- `parseKernelVersion(kverStr string) (KernelVersion, error)`:
  - Parses leading numeric/dot section only, stops at first non-dot non-digit suffix (e.g. `-default`).
  - Requires at least 2 components (e.g. `4.1` valid, `4` invalid).
  - Returns wrapped `errInvalidKernelVersion` on malformed input.
- `var getKernelVersion = gocompat.SyncOnceValues(...)`:
  - Calls `unix.Uname`, reads `uts.Release`, strips trailing `NUL`, parses once, memoized for process lifetime.
- `GreaterEqualThan(wantKver KernelVersion) (bool, error)`:
  - Retrieves cached host version.
  - Pads shorter side with zeros to equalize component lengths.
  - Lexicographic numeric compare via `gocompat.CmpCompare`; returns early on first difference.

**Dependencies**
- Stdlib: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- External: `golang.org/x/sys/unix` for `Uname`.
- Internal compat helpers: `gocompat.SyncOnceValues`, `gocompat.Max2`, `gocompat.CmpCompare`.

**Integration role**
- Vendored under containerd’s `filepath-securejoin/pathrs-lite` internal tree, likely consumed by higher-level secure path-resolution or feature-compat logic that must branch by kernel capability baseline.
- Caching avoids repeated syscalls and repeated parse work across many checks.

**Risks / edge cases**
- Strict parser rule (“at least two components”) may reject unusual release formats with only one numeric part.
- Parser error text mentions “dot(s) followed by non-digit”; actual rejection condition is broader (non-digit after separator context), so diagnostics can be slightly confusing.
- `GreaterEqualThan` mutates local slice variables with `append`; safe here, but callers passing shared backing arrays should not assume immutability semantics.
- Cached kernel version means no refresh if environment changes post-start (normally fine for kernel release).

**Study notes**
- Comparison semantics are intentionally tolerant of suffixes and component-count mismatches (`4` treated as `4.0...`).
- This module mirrors patterns seen across Docker/containerd/runc lineage, indicating common low-level portability logic being duplicated across projects.



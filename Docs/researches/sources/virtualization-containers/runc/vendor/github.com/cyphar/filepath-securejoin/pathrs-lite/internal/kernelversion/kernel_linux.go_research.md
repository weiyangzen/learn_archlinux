# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-037100-88cfdc258b78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

### Purpose
Provides Linux-only kernel version detection and comparison logic so callers can gate behavior on minimum kernel versions when direct feature probing is hard or unreliable.

### Important symbols / configuration
- `type KernelVersion []uint64`
  - Numeric representation of version components (`"4.1.2-foo"` -> `{4,1,2}`).
  - `String()` serializes components with `.`.
- `errInvalidKernelVersion`
  - Sentinel base error used by parser failures.
- `parseKernelVersion(kverStr string) (KernelVersion, error)`
  - Parses leading numeric-dot numeric sequence.
  - Stops at first non-dot non-digit suffix.
  - Requires at least 2 components.
- `getKernelVersion` (memoized var)
  - Initialized via `gocompat.SyncOnceValues(...)`.
  - Calls `unix.Uname`, reads `uts.Release`, trims NUL bytes, parses result.
- `GreaterEqualThan(wantKver KernelVersion) (bool, error)`
  - Compares host vs requested version lexicographically.
  - Zero-pads shorter side to equal length before compare.

### Dependencies
- Stdlib: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- External: `golang.org/x/sys/unix` for `Uname`.
- Internal compat layer: `.../internal/gocompat`
  - `SyncOnceValues`, `Max2`, `CmpCompare`.

### Integration role
- Sits in vendored `pathrs-lite` internals and likely supports kernel capability gating for secure path resolution/runtime behavior.
- Caches host kernel version globally to avoid repeated syscalls and parsing overhead.

### Risks / edge cases
- Parser accepts only versions with at least major+minor; single-component kernels are treated as invalid.
- Error text mentions dot-related issue even when separator is not dot; message may be slightly misleading.
- `wantKver` is mutated via `append` in `GreaterEqualThan` (safe for local copy, but can share backing array if caller reuses slice carefully).
- Relies on version-based gating; backported kernels may report old versions with newer features (or vice versa), so semantic mismatch risk remains.

### Study notes
- Comparison semantics intentionally treat missing components as `0`; this is important for callers passing `{4}` or comparing against short host versions.
- This implementation is intentionally shared-pattern code (noted in TODO) and mirrors common runtime/kernel checks across container ecosystem projects.


# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-037282-c0ede82683b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

### Purpose
Implements Linux kernel version detection and comparison for `pathrs-lite`.  
It parses the running kernel release string (from `uname`) into numeric components and answers: “is host kernel >= requested baseline?”

### Important symbols / configuration
- `type KernelVersion []uint64`
  - Numeric, component-wise kernel version model (`4.1.2` => `[4,1,2]`).
  - `String()` renders dot-separated numeric components.
- `errInvalidKernelVersion`
  - Sentinel error for parse failures.
- `parseKernelVersion(kverStr string) (KernelVersion, error)`
  - Parses leading numeric/dot prefix until first non-dot non-digit.
  - Requires at least 2 components.
  - Rejects malformed separators (e.g., non-digit after dot section).
- `var getKernelVersion = gocompat.SyncOnceValues(...)`
  - Lazily calls `unix.Uname`, strips NUL-terminated `Release`, parses once, caches result/error.
- `GreaterEqualThan(wantKver KernelVersion) (bool, error)`
  - Fetches cached host version.
  - Zero-pads shorter side to equal lengths.
  - Lexicographic numeric compare component-by-component.

### Dependencies
- Stdlib: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- External:
  - `golang.org/x/sys/unix` for `Uname`.
  - Internal compat helpers:
    - `gocompat.SyncOnceValues`
    - `gocompat.Max2`
    - `gocompat.CmpCompare`

### Integration role
This is a low-level capability gate utility inside vendored `filepath-securejoin/pathrs-lite`.  
Likely used by higher-level logic that must branch on kernel feature availability or avoid known broken behavior on older/backported kernels.

### Risks / edge cases
- Parsing is intentionally permissive for suffixes (`-default`, etc.) but strict about version section shape.
- Requires at least major+minor components; unusual release formats could fail.
- `GreaterEqualThan` mutates local slices via `append`; safe here (caller’s underlying array could be reused if shared, but function scope limits practical impact).
- Version-based gating can be wrong on heavily backported kernels (feature presence may not strictly match version).

### Study notes
- Behavior is closer to “numeric prefix compare” than full semantic versioning.
- Caching via `SyncOnceValues` means kernel version is read once per process lifecycle.
- Comparison semantics explicitly treat missing components as `0`, which is important for call sites passing short baselines (e.g., `[6,6]`).


# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-035206-8eec2f5a78d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

**Purpose**
- Provides Linux kernel version parsing and comparison helpers so callers can gate behavior on minimum kernel version support.
- Handles real-world kernel release strings with suffixes (e.g. distro tags), comparing only numeric components.

**Important symbols / configuration**
- `type KernelVersion []uint64`: numeric kernel version components.
- `(KernelVersion).String()`: dot-joins components.
- `parseKernelVersion(string) (KernelVersion, error)`: parses leading numeric/dot sequence; requires at least 2 numeric components.
- `errInvalidKernelVersion`: structured parse failure base error.
- `var getKernelVersion = gocompat.SyncOnceValues(...)`: one-time `uname` read + parse cache.
- `GreaterEqualThan(wantKver KernelVersion) (bool, error)`: compares host vs requested version with zero-padding of shorter side.

**Dependencies**
- Stdlib: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- OS syscall layer: `golang.org/x/sys/unix` (`unix.Uname`).
- Internal compat helpers: `.../internal/gocompat` (`SyncOnceValues`, `Max2`, `CmpCompare`).

**Integration role**
- Acts as a low-level capability gate utility for `pathrs-lite` logic that needs kernel-version-based decisions.
- Vendored under Podman dependency tree; likely used transitively by secure path-resolution features that depend on kernel behavior.

**Risks / edge cases**
- Parser accepts numeric prefix until first non-digit/non-dot; malformed separators in numeric section fail, but trailing suffix is silently ignored by design.
- Enforces at least two components; unusual kernels reporting only major may error.
- `GreaterEqualThan` mutates local slices via `append`; safe here because values are local copies, but worth remembering if refactored.
- Version-based gating can be wrong on heavily backported kernels (noted implicitly by package rationale).

**Study notes**
- Comparison semantics: missing components are treated as `0` on both sides.
- Host version retrieval is cached once per process, reducing syscall overhead and stabilizing behavior.
- Comments document provenance from Go stdlib/runc-style APIs and note ecosystem duplication concern (possible future extraction).


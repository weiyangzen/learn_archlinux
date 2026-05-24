# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-028842-1ac7421b75d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`

- **Purpose**: Package-level documentation for `internal/linux`; states this package reports runtime kernel feature support.
- **Important symbols/configuration**: Declares package `linux`; no executable symbols.
- **Dependencies**: None in this file.
- **Integration role**: Anchors intent for companion probes (`HasOpenat2`, `HasNewMountAPI`) used by higher layers to choose safe/available syscall paths.
- **Risks**: Minimal; documentation can drift from implementation if probes change.
- **Study notes**: Treat this as the contract: this package is capability-detection, not feature implementation.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`

- **Purpose**: Detect whether the kernel supports the “new mount API” needed by this library.
- **Important symbols/configuration**:
  - `HasNewMountAPI` (lazy memoized bool via `gocompat.SyncOnceValue`).
  - Uses `unix.OpenTree(..., "/", unix.OPEN_TREE_CLOEXEC)` as a syscall-level capability probe.
  - Enforces kernel version floor `>= 5.2` via `kernelversion.GreaterEqualThan`.
  - `//go:build linux` limits compilation to Linux.
- **Dependencies**:
  - `golang.org/x/sys/unix` for syscalls/constants.
  - Internal `gocompat` for once-cached evaluation.
  - Internal `kernelversion` for version gating.
- **Integration role**: Provides a single, cached predicate for callers to branch between new-mount-API logic and fallback behavior.
- **Risks**:
  - Probe returns `false` for any `OpenTree` failure, conflating “unsupported” with some runtime/policy failures.
  - Version-gating intentionally rejects backports (notably RHEL8 pathology), which may disable potentially working kernels by policy.
  - Assumes syscall set arrives together (5.2-era assumption); unusual distro kernels may violate this.
- **Study notes**:
  - The code prefers conservative disablement over partial/fragile enablement.
  - Important nuance: capability check is syscall + version policy, not syscall-only.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`

- **Purpose**: Detect runtime support for `openat2(2)`.
- **Important symbols/configuration**:
  - `HasOpenat2` (lazy memoized bool via `gocompat.SyncOnceValue`).
  - Probe call: `unix.Openat2(unix.AT_FDCWD, ".", &unix.OpenHow{ Flags: O_PATH|O_CLOEXEC, Resolve: RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT })`.
  - Linux-only build via `//go:build linux`.
- **Dependencies**:
  - `golang.org/x/sys/unix` for `Openat2`, `OpenHow`, and flags.
  - Internal `gocompat` for one-time caching.
- **Integration role**: Central runtime gate for secure path-resolution/open codepaths that rely on `openat2` resolution constraints.
- **Risks**:
  - Any probe error is treated as lack of support; some errors could be environmental rather than true kernel absence.
  - Probe semantics depend on specific resolve flags; behavior differences across kernels could affect detection sensitivity.
- **Study notes**:
  - Chosen flags test both syscall presence and key resolution features relevant to secure-join behavior.
  - Caching avoids repeated probe overhead and keeps branching deterministic within process lifetime.


# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-035207-e60a4bb74d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`

- **Purpose**
  - Package doc stub for `internal/linux`; states this package reports runtime kernel feature support.
- **Important symbols/configuration**
  - Declares package `linux`.
  - No executable code; license header is MPL-2.0.
- **Dependencies**
  - None in this file.
- **Integration role**
  - Serves as package-level documentation anchor for Linux capability probing used elsewhere in `pathrs-lite`.
- **Risks**
  - None directly; only risk is misunderstanding scope if callers assume broader behavior than “feature support detection.”
- **Study notes**
  - Treat this as the intent contract for sibling files (`HasOpenat2`, `HasNewMountAPI`).

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`

- **Purpose**
  - Detects whether the kernel supports the “new mount API” needed by this library.
- **Important symbols/configuration**
  - `//go:build linux`: Linux-only compilation.
  - `HasNewMountAPI`: lazily-evaluated cached boolean via `gocompat.SyncOnceValue(func() bool)`.
  - Probe syscall: `unix.OpenTree(...)` with `OPEN_TREE_CLOEXEC`.
  - Additional gate: `kernelversion.GreaterEqualThan(KernelVersion{5,2})` to reject likely problematic backports.
- **Dependencies**
  - `golang.org/x/sys/unix` for syscalls/constants.
  - Internal compat utility: `internal/gocompat` (once-value helper).
  - Internal kernel version helper: `internal/kernelversion`.
- **Integration role**
  - Provides a package-level capability flag likely consumed by higher-level path/mount logic to choose syscall strategy/fallback path.
- **Risks**
  - Conservative false negatives possible (any `open_tree` probe failure returns false).
  - Version gate intentionally excludes pre-5.2 backports even if partially functional.
  - Cached result means later environment changes (e.g., policy restrictions) are not re-evaluated.
- **Study notes**
  - Design favors stability/safety over maximum compatibility.
  - The check assumes core new-mount syscalls are introduced together; verify if targeting unusual vendor kernels.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`

- **Purpose**
  - Detects runtime availability of `openat2(2)` with handling for dynamic runtime policy changes.
- **Important symbols/configuration**
  - `//go:build linux`: Linux-only compilation.
  - `sawOpenat2Error gocompat.Bool`: one-way latch indicating any observed `openat2` failure.
  - `HasOpenat2`: function variable (not once-cached) that:
    - fast-fails if latch is set,
    - probes `unix.Openat2` using `OpenHow{Flags: O_PATH|O_CLOEXEC, Resolve: RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT}`,
    - sets latch on error, returns false thereafter.
- **Dependencies**
  - `golang.org/x/sys/unix` for `openat2` and flags.
  - `internal/gocompat` for atomic-like boolean wrapper.
- **Integration role**
  - Runtime feature gate for secure path resolution/open flows; likely controls whether callers use hardened `openat2` semantics vs fallback logic.
- **Risks**
  - One transient/probe-specific failure permanently disables `HasOpenat2` for process lifetime.
  - Intentional “fail-closed” behavior may reduce functionality under intermittent errors.
  - Race behavior is accepted explicitly; correctness target is monotonic disablement.
- **Study notes**
  - Unlike `HasNewMountAPI`, this is intentionally re-checkable until first error because seccomp can be applied mid-execution.
  - The chosen resolve flags indicate security-focused probing, not just syscall existence.


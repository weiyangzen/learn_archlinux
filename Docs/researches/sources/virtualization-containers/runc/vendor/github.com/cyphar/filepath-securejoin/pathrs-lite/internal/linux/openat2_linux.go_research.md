# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-037101-87e2cf5f1294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`
- **Purpose**: Package-level documentation for `internal/linux`; defines scope as runtime kernel feature detection.
- **Important symbols/configuration**: Declares package `linux`; no code symbols beyond doc comment.
- **Dependencies**: None in this file.
- **Integration role**: Serves as the conceptual entry point for adjacent feature probes (`openat2`, new mount API).
- **Risks**: Minimal; drift risk if comments stop matching actual probe behavior in other files.
- **Study notes**: Treat this as intent metadata; real behavior lives in per-feature probe files.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`
- **Purpose**: Detects whether the kernel supports the “new mount API” needed by this library.
- **Important symbols/configuration**:
  - `HasNewMountAPI`: memoized boolean probe via `gocompat.SyncOnceValue`.
  - Probe mechanism: `unix.OpenTree(...)` as a lightweight syscall presence test.
  - Additional guard: requires kernel version `>= 5.2` via `kernelversion.GreaterEqualThan` to avoid problematic backports (explicitly mentions RHEL8 pathology).
  - `//go:build linux` constrains compilation.
- **Dependencies**:
  - `golang.org/x/sys/unix` for syscalls/constants.
  - Internal: `gocompat` (once/memoization), `kernelversion` (version check).
- **Integration role**: Gatekeeper for mount-path implementations that rely on `fsopen/fsconfig/fsmount/open_tree`; likely used to choose safe fallback behavior.
- **Risks**:
  - Feature detection can be affected by seccomp or container policy (syscall blocked may look like “unsupported”).
  - Version-based rejection may disable usable backports on some distros (intentional conservative bias).
  - One-time cache means environment changes after first call are ignored.
- **Study notes**: Good example of combined capability + version gating, not just syscall existence.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`
- **Purpose**: Runtime detection of `openat2(2)` availability, with behavior adapted for dynamic seccomp changes.
- **Important symbols/configuration**:
  - `sawOpenat2Error gocompat.Bool`: one-way failure latch.
  - `HasOpenat2` function variable: executes probe each call unless latched false.
  - Probe syscall: `unix.Openat2` on `"."` with `OpenHow{Flags: O_PATH|O_CLOEXEC, Resolve: RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT}`.
  - On any error: `sawOpenat2Error.Store(true)`; future calls return false immediately.
  - `//go:build linux` constraint.
- **Dependencies**:
  - `golang.org/x/sys/unix`.
  - Internal: `gocompat` atomic-like bool wrapper.
- **Integration role**: Dynamic feature gate for secure path-resolution paths that depend on `openat2`; designed to degrade safely if syscall becomes blocked mid-process.
- **Risks**:
  - Any transient/non-support error permanently disables detection path in-process (intentional but coarse).
  - Race on latch is accepted; could mask brief edge outcomes but converges to conservative false.
  - Conservative failure model may reduce performance/features if an intermittent error occurs once.
- **Study notes**: Contrast with `HasNewMountAPI` memoization: this one is deliberately non-`Once` to handle runtime seccomp policy tightening.


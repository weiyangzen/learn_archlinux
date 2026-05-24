# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-033279-c2531931dfe1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`
- **Purpose:** Package-level doc stub for `internal/linux`; states this package reports kernel feature support.
- **Important symbols/configuration:** Declares package `linux`; no runtime logic.
- **Dependencies:** None in this file.
- **Integration role:** Entry-point documentation for feature-probe helpers used elsewhere in `pathrs-lite` to gate Linux-specific behavior.
- **Risks:** No functional risk here; only risk is documentation drift if probes evolve but doc stays generic.
- **Study notes:** Treat this as intent definition; real behavior is in per-feature probe files.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`
- **Purpose:** Detect whether the running kernel should be considered safe/usable for the “new mount API” path.
- **Important symbols/configuration:**
  - `HasNewMountAPI`: memoized boolean (`gocompat.SyncOnceValue`) computed once per process.
  - Probe syscall: `unix.OpenTree(..., unix.OPEN_TREE_CLOEXEC)` used as lightweight capability check.
  - Version gate: `kernelversion.GreaterEqualThan({5,2})` to reject likely problematic backports.
- **Dependencies:**
  - `golang.org/x/sys/unix` for raw Linux syscalls/constants.
  - Internal `gocompat` for once-cached value semantics.
  - Internal `kernelversion` for runtime kernel version comparison.
- **Integration role:** Central gate for code paths that rely on fsopen/fsconfig/fsmount/open_tree-era mount APIs; avoids enabling on kernels where behavior may be backported but unreliable.
- **Risks:**
  - Capability false negatives on kernels that support needed syscalls but fail this specific probe context.
  - Version-based rejection may disable workable vendor kernels (<5.2 with robust backports).
  - Ignores `GreaterEqualThan` error return, so version-read failures silently bias toward “unsupported.”
- **Study notes:** This is a conservative compatibility policy, not pure syscall-existence detection.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`
- **Purpose:** Detect runtime support for `openat2(2)`.
- **Important symbols/configuration:**
  - `HasOpenat2`: once-cached boolean probe.
  - Probe call: `unix.Openat2(AT_FDCWD, ".", OpenHow{Flags: O_PATH|O_CLOEXEC, Resolve: RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT})`.
- **Dependencies:**
  - `golang.org/x/sys/unix` for `Openat2`, `OpenHow`, and constants.
  - Internal `gocompat` for one-time memoization.
- **Integration role:** Feature flag for secure path-resolution flows that can use `openat2` resolve constraints.
- **Risks:**
  - Probe may conflate syscall absence with policy/LSM/seccomp denial (`err != nil` always maps to unsupported).
  - Resolve flags chosen for probing could fail on partial/quirky implementations even if baseline `openat2` exists.
- **Study notes:** Compared with mount probe, this file uses pure syscall attempt without explicit kernel version policy, so behavior is more environment-driven.


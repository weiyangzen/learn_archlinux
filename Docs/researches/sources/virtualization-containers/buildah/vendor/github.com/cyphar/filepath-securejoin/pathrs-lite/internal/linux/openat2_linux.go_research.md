# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-027671-425c1a6f724a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`
- **Purpose**: Package doc stub declaring `internal/linux` as a runtime kernel-feature detection layer.
- **Important symbols/config**: Only package declaration and licensing/build context; no runtime logic.
- **Dependencies**: None in this file.
- **Integration role**: Establishes the package intent used by other files (`HasNewMountAPI`, `HasOpenat2`) to gate Linux-specific behavior.
- **Risks**: No direct code risk; accuracy depends on implementation files.
- **Study notes**: Treat this as the package contract statement: “feature support on running kernel,” not compile-time capability.

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`
- **Purpose**: Exposes `HasNewMountAPI` to detect support for Linux new mount API (`fsopen/fsconfig/fsmount/open_tree` family).
- **Important symbols/configuration**:
  - `HasNewMountAPI`: memoized via `gocompat.SyncOnceValue(func() bool {...})`.
  - Probe syscall: `unix.OpenTree(-EBADF, "/", OPEN_TREE_CLOEXEC)` as lightweight runtime capability check.
  - Additional version gate: `kernelversion.GreaterEqualThan({5,2})` to reject problematic backports (explicit RHEL8 concern).
- **Dependencies**:
  - `golang.org/x/sys/unix` for syscall wrappers/constants.
  - `internal/gocompat` for once-value caching.
  - `internal/kernelversion` for kernel semantic version check.
- **Integration role**: Likely used upstream to choose modern mount workflow vs fallback path; prevents using APIs on unsupported/backported kernels.
- **Risks**:
  - One-time cache means environment changes after first call are ignored.
  - Probe may fail due to sandboxing/LSM/seccomp and be interpreted as “unsupported.”
  - Version check intentionally favors safety over permissiveness; may disable functional backports.
- **Study notes**: The design combines **actual syscall probing** plus **policy gate** (>=5.2), not just one or the other.

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`
- **Purpose**: Runtime detection for `openat2(2)` availability with dynamic failure handling.
- **Important symbols/configuration**:
  - `sawOpenat2Error gocompat.Bool`: one-way failure latch.
  - `HasOpenat2` (function variable, not once-cached): returns false immediately if latch set.
  - Probe call: `unix.Openat2(AT_FDCWD, ".", OpenHow{Flags: O_PATH|O_CLOEXEC, Resolve: RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT})`.
  - On any error, sets latch and permanently disables future attempts.
- **Dependencies**:
  - `golang.org/x/sys/unix`.
  - `internal/gocompat` atomic bool wrapper.
- **Integration role**: Guards use of `openat2`-based secure path resolution; supports runtime transition to “unsupported” mode if seccomp is applied later.
- **Risks**:
  - Any transient error (not only `ENOSYS`) permanently disables detection path.
  - One-way latch can create false negatives if early environment is constrained.
  - Intentional race tolerance (“doesn’t matter if we race”) is safe for monotonic false-setting but reduces diagnostic granularity.
- **Study notes**: Unlike `HasNewMountAPI`, this is intentionally **not** `sync.Once` because process seccomp policies can change during execution.


# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-028838-0304a32001c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/at_linux.go`
- **Purpose:** Linux-only wrappers for `*at(2)`-style syscalls (`openat`, `fstatat`, `faccessat`, `readlinkat`, `statx`) using the package `Fd` interface, with safer error-path naming and mount-ID probing.
- **Important symbols/configuration:** `prepareAt`, `Openat`, `Fstatat`, `Faccessat`, `Readlinkat`, `GetMountID`; constants `_STATX_MNT_ID_UNIQUE` and `wantStatxMntMask`; cached feature probe `hasStatxMountID` via `gocompat.SyncOnceValue`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `path/filepath`, `runtime`, `fmt`, and internal `gocompat`.
- **Integration role:** Core syscall adapter layer for secure path-walk logic elsewhere in `pathrs-lite`; standardizes `O_CLOEXEC`, wraps errors as `os.PathError`, and preserves fd object lifetime with `runtime.KeepAlive`.
- **Risks:** `prepareAt` intentionally uses `-EBADF` when `dir == nil` to reject cwd-relative behavior; this is security-relevant and callers must expect failures on relative paths. `Readlinkat` buffer growth loop can expand under unusual link lengths. `GetMountID` returns `0,nil` on unsupported kernels, so callers must treat `0` as “unknown/not available,” not necessarily a real mount identity.
- **Study notes:** The code distinguishes “informational path string” vs actual syscall argument carefully; this avoids accidental unsafe path reuse while still producing useful diagnostics.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd.go`
- **Purpose:** Defines a minimal `Fd` abstraction compatible with `*os.File`, enabling wrappers that alter close behavior without changing call sites.
- **Important symbols/configuration:** Interface `Fd` (`Close`, `Name`, `Fd`), `noClose` wrapper, `NopCloser`.
- **Dependencies:** `io`, `os`.
- **Integration role:** Base type contract used by all other files in this package; lets higher-level logic pass “file-like” handles uniformly.
- **Risks:** `NopCloser` only suppresses explicit `Close`; comment notes GC/finalizer behavior can still close underlying descriptors unless caller manages finalizers.
- **Study notes:** Compile-time interface assertions ensure both `*os.File` and wrapper types satisfy `Fd`, reducing substitution surprises.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd_linux.go`
- **Purpose:** Linux fd utilities: duplicate descriptors, stat wrappers, and dead-inode detection.
- **Important symbols/configuration:** `DupWithName`, `Dup`, `Fstat`, `Fstatfs`, `IsDeadInode`; `F_DUPFD_CLOEXEC` for safe dup semantics.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `runtime`, `fmt`, and internal package errors from `internal`.
- **Integration role:** Supplies low-level fd lifecycle/state checks used by secure traversal logic to detect raced deletion/unlink scenarios.
- **Risks:** `IsDeadInode` treats `nlink==0` as suspicious and maps to security-oriented errors (`ErrDeletedInode`/`ErrInvalidDirectory`); callers must handle these as integrity failures, not ordinary transient IO errors.
- **Study notes:** `runtime.KeepAlive` appears after syscalls to guard against premature finalization of wrapper objects holding the descriptor.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/mount_linux.go`
- **Purpose:** Linux mount API wrappers for modern fd-based mount operations (`fsopen`, `fsmount`, `open_tree`).
- **Important symbols/configuration:** `Fsopen`, `Fsmount`, `OpenTree`; enforced CLOEXEC flags (`FSOPEN_CLOEXEC`, `FSMOUNT_CLOEXEC`, `OPEN_TREE_CLOEXEC`).
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `runtime`; relies on shared `prepareAt`.
- **Integration role:** Bridges secure fd/path handling with mount-tree operations, likely supporting namespace/mount-safe workflows in container/runtime contexts.
- **Risks:** Kernel/version support for these newer syscalls can vary; errors are surfaced as syscall/path errors and must be propagated distinctly from logical policy failures.
- **Study notes:** Naming of returned `*os.File` (`fscontext:*`, `fsmount:*`) is diagnostic metadata, not filesystem paths.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go`
- **Purpose:** Wrapper for `openat2(2)` with bounded retry logic for scoped resolution race errors.
- **Important symbols/configuration:** `Openat2`, `scopedLookupShouldRetry`, `scopedLookupMaxRetries=128`; retry triggers for `RESOLVE_IN_ROOT|RESOLVE_BENEATH` with `EAGAIN`/`EXDEV`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `runtime`, `errors`; shared `prepareAt`.
- **Integration role:** Critical secure-open primitive for path resolution constraints; encapsulates kernel race semantics so callers get a cleaner API.
- **Risks:** Mutates `how.Flags` in place to force `O_CLOEXEC`; callers reusing the same `OpenHow` should expect this side effect. Bounded retries reduce infinite-loop risk but can still return transient errors under heavy rename/mount churn or adversarial conditions.
- **Study notes:** Retry policy is intentionally conservative: tolerate known kernel-scoped lookup races, then fail with `os.PathError` to preserve visibility and caller control.


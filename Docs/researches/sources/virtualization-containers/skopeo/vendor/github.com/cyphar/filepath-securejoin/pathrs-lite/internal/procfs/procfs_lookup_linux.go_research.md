# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-037284-4757f8519c3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go`

**Purpose**
- Implements Linux-only safe `/proc` handle management for `pathrs-lite`.
- Provides higher-level APIs to open/read `/proc`, `/proc/self`, `/proc/thread-self`, reopen FDs via `/proc/thread-self/fd`, and verify procfs safety properties.

**Important symbols / configuration**
- Procfs identity checks:
  - `procSuperMagic` (`0x9fa0`) and `procRootIno` (`1`).
  - `verifyProcHandle`, `verifyProcRoot`.
- Mount feature detection:
  - `procfsFeatures{hasSubsetPid}` via `getProcfsFeatures` (`fsopen/fsconfig`).
  - `subset=pid` and optional `hidepid=ptraceable` when available.
- Proc root acquisition paths:
  - Preferred: `privateProcRoot` via `newPrivateProcMount` or `clonePrivateProcMount`.
  - Fallback: `unsafeHostProcRoot` (`/proc` direct open).
- `Handle`:
  - `Inner fd.Fd`, `isSubset`.
  - Cached global subset-safe handle via `getCachedProcRoot`.
- Base selection:
  - `procfsBase` enum: `ProcRoot`, `ProcSelf`, `ProcThreadSelf`.
  - `prefix()` has compatibility fallback for older kernels lacking `/proc/thread-self`.
- Thread-safety for thread-local proc paths:
  - `open(ProcThreadSelf, ...)` locks OS thread and returns `ProcThreadSelfCloser`.
- Overmount checks:
  - `checkSubpathOvermount` compares mount IDs.
- Public helpers:
  - `OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenSelf`, `OpenRoot`, `OpenPid`, `OpenThreadSelf`, `Readlink`, `ProcSelfFdReadlink`, `CheckProcSelfFdPath`, `ReopenFd`.
- Test controls:
  - `hookForce*` variables to force fallback branches in tests.

**Dependencies**
- External: `golang.org/x/sys/unix`, Go runtime/os/errors/io/strconv/fmt.
- Internal packages:
  - `fd` for fd syscalls/wrappers (`Fsopen`, `Fsmount`, `OpenTree`, `GetMountID`, etc.).
  - `linux` for feature probes (`HasNewMountAPI`).
  - `gocompat` for `SyncOnceValue`.
  - `assert`, `internal` error values.

**Integration role**
- Core procfs safety layer consumed by resolver code (`procfs_lookup_linux.go`) and any callers needing robust proc-based file identity/reopen behavior.
- Bridges kernel capability differences (new mount API/openat2/thread-self availability) with secure fallback behavior.

**Risks / limitations**
- Security degrades when private mount creation fails and fallback uses host `/proc` (explicitly acknowledged).
- `CheckProcSelfFdPath` is documented as inherently racy.
- `ProcThreadSelf` fallback to `/proc/self` on older kernels / pid namespace mismatch may be less precise.
- Overmount checks rely on point-in-time mount ID comparisons; stronger guarantees require private detached proc mount context.

**Study notes**
- Pay attention to `runtime.LockOSThread` contract: caller must invoke returned closer.
- `subset=pid` detection uses absence of `/proc/uptime`; this drives cache eligibility.
- Safety model is layered: procfs type/inode verification + mount ID checks + openat2/no-magiclink semantics where available.

---

## `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go`

**Purpose**
- Implements minimal secure lookup within an already-validated procfs root (`procfsLookupInRoot`).
- Designed specifically for procfs needs (not full generic path resolution), with `O_PATH|O_NOFOLLOW`-style behavior.

**Important symbols / configuration**
- Main entry: `procfsLookupInRoot(procRoot fd.Fd, unsafePath string)`.
- Fast path when available:
  - `openat2` with `RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS`.
  - Open flags: `O_PATH | O_NOFOLLOW | O_CLOEXEC`.
- Manual fallback path rules:
  - Reject absolute paths.
  - Reject `..`.
  - Follow non-trailing symlinks only (to emulate `O_NOFOLLOW` terminal behavior).
  - Reject absolute symlink targets (treated as possible magic-link breakout).
  - Enforce `consts.MaxSymlinkLimit` (`ELOOP` on overflow).
  - Verify each opened component remains on procfs (`verifyProcHandle`) and not overmounted (`checkSubpathOvermount`).
- Wraps unsafe resolution errors with `errUnsafeProcfs` using `gocompat.WrapBaseError`.

**Dependencies**
- External: `golang.org/x/sys/unix`, stdlib path/string/os/filepath/fmt.
- Internal:
  - `fd` open/readlink/dup helpers.
  - `linux.HasOpenat2`.
  - `consts.MaxSymlinkLimit`.
  - `internal.ErrPossibleBreakout`.
  - procfs-local verifiers from sibling file.

**Integration role**
- Low-level path resolver used by `Handle.lookup` in `procfs_linux.go`.
- Critical enforcement point for “stay inside trusted procfs mount, avoid mount crossing/magic-link attacks”.

**Risks / limitations**
- Intentional feature restrictions: no `..`, no absolute symlink jumps, no partial lookup stack semantics.
- Behavior/security differs by kernel capability:
  - Stronger and simpler with `openat2`.
  - Manual emulation path is more complex and thus higher maintenance risk.
- Correctness depends on prior proc root validation and on mount-ID checks remaining meaningful during operation.

**Study notes**
- This file is the policy-heavy resolver; the sibling file handles mount acquisition/caching/thread handling.
- Compare manual loop logic directly against `openat2` resolve flags to reason about equivalence and edge cases.
- The resolver’s strictness is deliberate for procfs attack surface reduction, not general filesystem compatibility.


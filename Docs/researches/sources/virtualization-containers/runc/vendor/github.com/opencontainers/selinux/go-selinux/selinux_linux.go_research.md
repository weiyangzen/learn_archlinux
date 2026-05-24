# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-037125-ea09f4f2f7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- **Purpose**: Package-level documentation for `selinux`; shows high-level usage pattern (`EnforceMode` check + `SetEnforceMode`).
- **Important symbols/config**: No runtime logic; only package declaration and example import path `github.com/opencontainers/selinux/go-selinux`.
- **Dependencies**: None in code (doc comment only).
- **Integration role**: Entry-point docs for vendored SELinux helper API used by container runtimes.
- **Risks**: Example is minimal and does not show thread-locking requirements required by several label APIs.
- **Study notes**: Treat this file as intent/usage guidance; behavior is defined in `selinux.go` + platform files.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- **Purpose**: Public API surface for SELinux operations (mode management, context parsing, labeling, MCS reservation, container label helpers).
- **Important symbols/config**:
  - Mode constants: `Enforcing=1`, `Permissive=0`, `Disabled=-1`.
  - Category bounds: `maxCategory=1024`, `DefaultCategoryRange`, mutable `CategoryRange` (deprecated global, prefer `SetCategoryRange`).
  - Key exported errors: `ErrMCSAlreadyExists`, `ErrEmptyPath`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrLevelSyntax`, `ErrContextMissing`, `ErrVerifierNil`, `ErrNotTGLeader`.
  - `Context` type: `map[string]string` with `Get()`/`NewContext()`.
- **Dependencies**: Delegates almost all behavior to platform-specific internals (`*_linux.go` / `*_stub.go`).
- **Integration role**: Stable facade for callers (including runc) while hiding OS/build-specific implementation.
- **Risks**:
  - Several APIs require caller-side `runtime.LockOSThread()` discipline (documented but easy to misuse).
  - Deprecated functions remain exposed; mixed usage can cause inconsistency in future upgrades.
  - Global mutable state (`CategoryRange`, label reservations) can create cross-call coupling.
- **Study notes**: Read this file first for capability map, then trace each function to Linux implementation for real behavior and failure modes.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- **Purpose**: Linux implementation of SELinux operations: procfs/selinuxfs I/O, xattr label changes, MLS/MCS parsing/math, context resolution, and container label allocation.
- **Important symbols/config**:
  - Files/paths: `/sys/fs/selinux`, `/etc/selinux/config`, policy root (`SELINUXTYPE`), context sources (`/usr/share/containers/selinux/contexts` or `.../contexts/lxc_contexts`).
  - State: `selinuxState` (`enabled` cache + `mcsList` mutex-protected reservation set).
  - Context/MLS structures: `level`, `mlsRange`, `calculateGlbLub`, parser helpers (`parseLevelItem`, `catsToBitset`).
  - Secure proc access helpers: `openProcThreadSelf`, `openProcSelf`, `openProcPid` using `pathrs-lite/procfs` + `pathrs.Reopen`.
  - Label loading and one-time init: `loadLabels` (`sync.OnceValue`) also sets `privContainerMountLabel`.
- **Dependencies**:
  - `golang.org/x/sys/unix` for syscalls/xattrs/sockopts.
  - `github.com/cyphar/filepath-securejoin/pathrs-lite` (+ `procfs`) for safer proc path handling.
  - `github.com/opencontainers/selinux/pkg/pwalkdir` for recursive relabel traversal.
- **Integration role**: Core runtime engine behind exported API in `selinux.go`; directly touches kernel SELinux interfaces and policy files.
- **Risks**:
  - `pidLabel` currently returns `("", nil)` when proc open fails, which can hide real errors.
  - `uniqMcs` uses non-crypto RNG (`math/rand/v2`); comment says acceptable, but predictability may matter in some threat models.
  - Recursive `chcon` can race with filesystem changes; code handles `ENOENT` but large-tree relabeling remains operationally risky.
  - Heavy reliance on host policy file layout; missing/malformed policy data degrades behavior silently in some paths.
- **Study notes**:
  - Track thread-vs-thread-group semantics (`/proc/thread-self` vs `/proc/self`) carefully.
  - Review one-time caches (`sync.OnceValue`) when debugging dynamic policy/environment changes.
  - `reserveLabel`/`releaseLabel` are process-local coordination, not global system locks.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- **Purpose**: Non-Linux stub implementation (`//go:build !linux`) so package compiles cross-platform.
- **Important symbols/config**: Mirrors Linux function set but mostly returns zero-values / nil errors / disabled mode.
- **Dependencies**: None beyond package-local types.
- **Integration role**: Build portability layer; allows consumers to import package on non-Linux without SELinux functionality.
- **Risks**:
  - No-op success semantics can mask unsupported behavior if callers do not gate on `GetEnabled()` or OS checks.
  - Tests that run only on non-Linux can pass while missing Linux-specific failures.
- **Study notes**: Treat as compatibility shim, not behavior reference.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- **Purpose**: Robust wrappers for `getxattr`/`lgetxattr` with EINTR retry and ERANGE resize handling.
- **Important symbols/config**:
  - Functions: `getxattr`, `lgetxattr`, `dogetxattr`, `doLgetxattr`.
  - Pattern: initial 128-byte buffer, retry with probed size when `ERANGE`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Utility layer used by label readers (`fileLabel`, `lFileLabel`) in Linux implementation.
- **Risks**:
  - No hard cap on attribute size allocation after ERANGE probe (could allocate large buffers if kernel reports large size).
  - Unix errno comparisons are direct/bare; behavior is platform syscall dependent.
- **Study notes**: Good example of syscall-safe read pattern for variable-length xattrs; pair with label trimming logic in `selinux_linux.go`.


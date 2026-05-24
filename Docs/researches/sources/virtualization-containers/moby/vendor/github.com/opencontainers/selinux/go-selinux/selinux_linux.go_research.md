# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-033872-4c6a8e39f09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- Purpose: Package-level docs for `selinux`; shows intended high-level use (`EnforceMode`, `SetEnforceMode`).
- Important symbols/config: No runtime logic; establishes public import path and mode constants usage pattern.
- Dependencies: None beyond package declaration.
- Integration role: Entry documentation for vendored API surface consumed by Moby/container code.
- Risks: Example is minimal and omits thread-affinity caveats required by several setters.
- Study notes: Treat as API intent, not behavior spec.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- Purpose: Public API layer and shared constants/errors/types; delegates implementation to OS-specific files.
- Important symbols/config:
  - Modes: `Enforcing`, `Permissive`, `Disabled`.
  - MCS bounds: `maxCategory`, `DefaultCategoryRange`, mutable `CategoryRange`, `SetCategoryRange`.
  - Errors: `ErrMCSAlreadyExists`, `ErrEmptyPath`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrLevelSyntax`, `ErrContextMissing`, `ErrVerifierNil`, `ErrNotTGLeader`.
  - Types: `ProcessKind` (`Regular`, `Init`, `KVM`), `Context` map.
  - Deprecated APIs retained for compatibility: `CategoryRange` variable usage, `ReserveLabel`, `KVMContainerLabels`, `InitContainerLabels`, `ContainerLabels`, `ROFileLabel`.
- Dependencies: `errors` plus internal funcs (`setFileLabel`, `readConThreadSelf`, etc.) implemented in linux/stub files.
- Integration role: Stable façade for callers in Moby/runtime code, hiding platform differences and SELinux filesystem details.
- Risks:
  - Global mutable `CategoryRange` can affect label allocation behavior process-wide.
  - Many APIs require caller `runtime.LockOSThread` discipline; misuse can mislabel resources.
  - Deprecated methods still exposed, increasing mixed-usage risk.
- Study notes: This file is the compatibility contract; behavioral details live in `selinux_linux.go`.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- Purpose: Linux implementation for SELinux state detection, context parsing, label I/O, MCS allocation, relabeling, and default-context resolution.
- Important symbols/config:
  - Paths/config: `/sys/fs/selinux`, `/etc/selinux/config`, context files (`contexts/users`, `default_contexts`, `failsafe_context`), xattr `security.selinux`.
  - State/caching: `selinuxState` (`enabled`, `mcsList`), `sync.OnceValue` for mountpoint/policy root/labels.
  - Safe proc access wrappers: `openProcThreadSelf`, `openProcSelf`, `openProcPid` via `pathrs-lite/procfs`.
  - MLS/MCS logic: `level`, `mlsRange`, parsing (`parseLevelItem`, `rangeStrToMLSRange`), intersection (`calculateGlbLub`), unique category generation (`uniqMcs`).
  - Label profiles: `kvm/init/process/file` loading and `setProcessKind`.
  - Relabeling guardrails: `chcon` denylist for critical system paths; recursive walk via `pwalkdir`.
- Dependencies:
  - External: `golang.org/x/sys/unix`, `github.com/cyphar/filepath-securejoin/pathrs-lite` (+`procfs`), `github.com/opencontainers/selinux/pkg/pwalkdir`.
  - Standard libs: `os`, `io`, `bufio`, `filepath`, `math/big`, `math/rand/v2`, `sync`, etc.
- Integration role: Core SELinux behavior used by container label setup, process transitions, file relabeling, and context validation.
- Risks:
  - `pidLabel` returns `("", nil)` on open error, potentially masking failures.
  - `SetCategoryRange` + random `uniqMcs` are process-global and lock-backed; behavior depends on shared mutable state.
  - `chcon` recursion can race with filesystem changes; ENOENT is intentionally ignored.
  - `setKeyLabel` has thread-group-leader constraint; non-leader callers get `ErrNotTGLeader`.
  - Fallbacks on missing config/context files may silently degrade to empty labels.
- Study notes:
  - Thread-vs-process label writes are intentionally split (`thread-self` vs `self`) for correctness.
  - Security posture includes path-safe proc reopening and SELinux mount verification (`SELINUX_MAGIC`, RW check).

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- Purpose: Non-Linux build stub (`//go:build !linux`) providing no-op implementations.
- Important symbols/config: Mirrors full API signatures; mostly returns zero values, nil errors, or `Disabled`.
- Dependencies: None beyond package types.
- Integration role: Keeps cross-platform builds compiling without SELinux support.
- Risks:
  - Silent success/no-op behavior can hide missing SELinux enforcement in tests on non-Linux platforms.
  - Feature detection must rely on `GetEnabled()`/mode checks, not just error handling.
- Study notes: Useful for portability; unsuitable for validating SELinux semantics.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- Purpose: Robust xattr read helpers (`getxattr`, `lgetxattr`) with retry/resize handling.
- Important symbols/config:
  - Retries on `EINTR`.
  - Handles `ERANGE` by probing required size with zero-length buffer, then reallocating.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Low-level utility used by label readers in linux implementation (`fileLabel`, `lFileLabel`).
- Risks:
  - Standard syscall error surfacing; callers must wrap with path context (done upstream).
  - Buffer resizing loop depends on kernel-returned size correctness.
- Study notes: Good reference for safe xattr read pattern under signal interruption and variable-size attributes.


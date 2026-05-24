# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-037377-ab9327754740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- **Purpose**: Package-level docs for `selinux`; sets expectation that this is a high-level SELinux interface.
- **Important symbols/config**: Example uses `EnforceMode`, `Enforcing`, `SetEnforceMode`.
- **Dependencies**: None beyond package import in example.
- **Integration role**: Entry-point documentation for consumers (like container runtimes/tools) using this vendored library.
- **Risks**: Example is minimal and doesn’t show thread-affinity caveats required by some label-changing calls.
- **Study notes**: Read this together with `selinux.go` comments, which carry the operational constraints.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- **Purpose**: Public API surface and constants/errors for SELinux operations; mostly thin wrappers over platform-specific internals.
- **Important symbols/config**:
  - Mode constants: `Enforcing`, `Permissive`, `Disabled`.
  - Category controls: `maxCategory`, `DefaultCategoryRange`, mutable `CategoryRange`, `SetCategoryRange`.
  - Error contract: `ErrMCSAlreadyExists`, `ErrEmptyPath`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrLevelSyntax`, `ErrContextMissing`, `ErrVerifierNil`, `ErrNotTGLeader`.
  - Label/context APIs: file labels, process/thread labels, socket/key labels, context parsing, MCS reservation, container label allocation.
  - Deprecated APIs still present for compatibility.
- **Dependencies**: Delegates almost everything to `selinux_linux.go` or `selinux_stub.go`.
- **Integration role**: Stable interface boundary for upstream callers; hides Linux vs non-Linux implementation differences.
- **Risks**:
  - Several calls require `runtime.LockOSThread` discipline; misuse can mislabel work on goroutine migration.
  - `CategoryRange` is global mutable state; concurrent policy assumptions across callers can conflict.
  - Deprecated functions still callable, so legacy behavior remains part of compatibility surface.
- **Study notes**: Treat this file as the contract; trace each wrapper to Linux implementation for real behavior and edge cases.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- **Purpose**: Linux implementation of SELinux behavior: enablement detection, procfs/selinuxfs I/O, label xattrs, MLS/MCS math, container label generation, context/user mapping.
- **Important symbols/config**:
  - Paths/config: `selinuxDir`, `selinuxConfig`, `selinuxfsMount`, `contextFile`, policy-relative files via `policyRoot()`.
  - State: `selinuxState` (`mcsList`, cached enabled flag, mutex), `privContainerMountLabel`, `readOnlyFileLabel`.
  - Secure proc access wrappers: `openProcThreadSelf`, `openProcSelf`, `openProcPid` using `pathrs-lite/procfs`.
  - SELinux mount detection: `getSelinuxMountPoint`, `verifySELinuxfsMount`, `findSELinuxfsMount`.
  - MLS/MCS parsing + algebra: `parseLevelItem`, `catsToBitset`, `rangeStrToMLSRange`, `calculateGlbLub`.
  - Label lifecycle: `reserveLabel`, `checkLabel`, `releaseLabel`, `uniqMcs`, `addMcsProc`, `addMcs`.
  - Context resolution: `getSeUserByName`, `getDefaultContextWithLevel`, fallback chain user->default->failsafe.
  - Relabeling: `chcon`/`rchcon` with hardcoded protected path exclusions.
- **Dependencies**:
  - External libs: `golang.org/x/sys/unix`, `github.com/cyphar/filepath-securejoin/pathrs-lite` (+`procfs`), `github.com/opencontainers/selinux/pkg/pwalkdir`.
  - OS filesystems: `/proc`, `/sys/fs/selinux`, `/etc/selinux`, policy context files.
- **Integration role**: Core runtime logic used by all public APIs in `selinux.go`; this is where actual enforcement and policy interactions happen.
- **Risks**:
  - `pidLabel` returns `("", nil)` on `openProcPid` error, which can mask failures.
  - Global mutable/shared state (`state`, `CategoryRange`) can create cross-caller coupling.
  - `uniqMcs` uses pseudo-random category selection; collision handled via retry, but behavior is probabilistic.
  - `chcon` recursive relabel can race with file deletion (partially handled) and relies on a static denylist for dangerous paths.
  - Behavior depends heavily on host SELinux/procfs availability and policy file correctness.
- **Study notes**:
  - Follow call chains from API wrappers to these functions to understand real semantics.
  - Pay special attention to thread vs thread-group operations (`/proc/thread-self` vs `/proc/self`), and label reservation bookkeeping.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- **Purpose**: Non-Linux build stub (`//go:build !linux`) providing no-op/safe-default implementations.
- **Important symbols/config**: Mirrors Linux function set so public API compiles cross-platform; returns empty values or `nil`, mode defaults to `Disabled`.
- **Dependencies**: None meaningful; no syscalls.
- **Integration role**: Portability shim to keep callers buildable where SELinux is not relevant.
- **Risks**:
  - Silent success behavior can hide missing SELinux enforcement in cross-platform tests.
  - Callers must not assume returned `nil` means real labeling occurred on non-Linux.
- **Study notes**: Validate platform assumptions in higher layers; gate security-sensitive flows on `GetEnabled()` and runtime OS expectations.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- **Purpose**: Low-level xattr helpers for reading SELinux labels with robust buffer sizing and EINTR retry logic.
- **Important symbols/config**:
  - `lgetxattr` / `getxattr`: start with 128-byte buffer; on `ERANGE`, query size then retry with exact allocation.
  - `doLgetxattr` / `dogetxattr`: retry loops for `EINTR`.
- **Dependencies**: `golang.org/x/sys/unix` syscalls.
- **Integration role**: Supports `fileLabel`/`lFileLabel` in Linux implementation; foundational for label read correctness.
- **Risks**:
  - Direct syscall-level errors propagate; callers need proper path/error context (added in higher layer).
  - Allocation size comes from kernel-reported value; malformed environments could still drive large allocations.
- **Study notes**: This file is intentionally small and reliability-focused; pair with `fileLabel`/`lFileLabel` for full error semantics.


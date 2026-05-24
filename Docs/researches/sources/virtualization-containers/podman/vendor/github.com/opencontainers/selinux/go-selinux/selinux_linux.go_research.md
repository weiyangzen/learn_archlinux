# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-035433-61781368f48d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- **Purpose:** Package-level docs for `selinux`; defines the high-level contract and a minimal enforcement-mode usage example.
- **Important symbols/config:** No runtime symbols; only `package selinux` and example use of `EnforceMode`/`SetEnforceMode`.
- **Dependencies:** None beyond import example.
- **Integration role:** Entry documentation for vendored SELinux helper library used by Podman/container labeling flows.
- **Risks:** Docs are minimal; do not mention thread-affinity requirements that many setters require.
- **Study notes:** Treat this as orientation only; real behavior is in `selinux.go` + OS-specific files.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- **Purpose:** Public API surface for SELinux operations; mostly thin wrappers delegating to platform implementations.
- **Important symbols/config:**  
  - Modes: `Enforcing=1`, `Permissive=0`, `Disabled=-1`.  
  - Category controls: `maxCategory=1024`, `DefaultCategoryRange`, mutable `CategoryRange`, `SetCategoryRange`.  
  - Error contract: `ErrMCSAlreadyExists`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrNotTGLeader`, etc.  
  - Core API groups: label I/O (`SetFileLabel`, `FileLabel`, `L*`), proc/thread attrs (`SetExecLabel`, `SetTaskLabel`, `SetSocketLabel`, `SetKeyLabel`), context math/parsing (`NewContext`, `CalculateGlbLub`, `CopyLevel`), container label allocators (`KVMContainerLabel`, `InitContainerLabel`), relabeling (`Chcon`), policy user/context lookup (`SEUserByName`, `GetDefaultContextWithLevel`).
- **Dependencies:** Only `errors` directly; relies on same-package implementations in `*_linux.go` / `*_stub.go`.
- **Integration role:** Stable facade consumed by Podman code without needing to know Linux/syscall details.
- **Risks:**  
  - `CategoryRange` is global mutable state; race-prone if changed dynamically by multiple callers.  
  - Several APIs require caller-side `runtime.LockOSThread`; misuse can mislabel operations.  
  - Deprecated functions still present; downstream callers may keep depending on legacy behavior.
- **Study notes:** Start here to map API semantics, then trace each wrapper into Linux implementation.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- **Purpose:** Linux implementation of SELinux API: procfs interactions, xattr labeling, MCS allocation, MLS range math, context-file parsing, and safety checks.
- **Important symbols/config:**  
  - Paths/config: `selinuxfsMount=/sys/fs/selinux`, `/etc/selinux/config`, policy roots, context files, `xattrNameSelinux`.  
  - State: `selinuxState` (`enabled`, `mcsList` + mutex), `policyRoot` (`sync.OnceValue`), `loadLabels` cache.  
  - Secure proc access helpers: `openProcThreadSelf`, `openProcSelf`, `openProcPid` via `pathrs-lite/procfs` + `pathrs.Reopen`.  
  - Labeling ops: `setFileLabel`, `lSetFileLabel`, `fileLabel`, `lFileLabel`, `setFSCreateLabel`, `peerLabel`, `setKeyLabel`.  
  - MLS/MCS logic: `parseLevelItem`, `rangeStrToMLSRange`, `calculateGlbLub`, `uniqMcs`, `mcsAdd/Delete`.  
  - Container defaults: `label/loadLabels`, `kvmContainerLabel`, `initContainerLabel`, `containerLabels`, privileged mount label bootstrap.  
  - Relabeling guardrails: `chcon` exclude-list for critical host paths; recursive `rchcon` with ENOENT tolerance.
- **Dependencies:** stdlib + `golang.org/x/sys/unix`, `github.com/cyphar/filepath-securejoin/pathrs-lite` (+`procfs`), `github.com/opencontainers/selinux/pkg/pwalkdir`.
- **Integration role:** Core runtime engine backing the public API; directly mediates between Podman and kernel SELinux interfaces.
- **Risks:**  
  - `pidLabel` returns `("", nil)` on `openProcPid` error, potentially swallowing failures.  
  - SELinux-enabled detection and label caches are `sync.OnceValue`; policy/mount changes after init won’t be re-read.  
  - `uniqMcs` uses pseudo-random generation; collision retries are handled, but global state sharing requires disciplined reserve/release usage.  
  - `chcon` recursion can race filesystem changes; handled partially (ENOENT ignored), but partial relabel outcomes remain possible.
- **Study notes:** High-value areas for deep review: thread-vs-process attr semantics, MCS lifecycle correctness across container creation/destruction, and error propagation consistency.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- **Purpose:** Non-Linux build stub (`//go:build !linux`) providing no-op implementations for API compatibility.
- **Important symbols/config:** Mirrors almost all internal functions; mostly returns zero values / `nil`, and mode getters return `Disabled`/`false`.
- **Dependencies:** None.
- **Integration role:** Allows cross-platform compilation of consumers while disabling SELinux behavior off Linux.
- **Risks:** Silent success on non-Linux can hide logic mistakes in higher layers if callers expect real enforcement/validation.
- **Study notes:** Verify callers gate behavior with `GetEnabled()` and do not treat stubbed success as actual policy application.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- **Purpose:** Robust wrappers for `getxattr`/`lgetxattr` with EINTR retry and ERANGE resizing loops.
- **Important symbols/config:** `lgetxattr`, `getxattr`, internal retry helpers `doLgetxattr`, `dogetxattr`; starts with 128-byte buffer, re-queries size on `ERANGE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Low-level utility used by label-read functions in Linux implementation for SELinux xattrs.
- **Risks:** Standard syscall edge cases are handled; remaining risk is caller interpretation of returned bytes (NUL trimming handled upstream).
- **Study notes:** This file is a reliability layer; correctness depends on upstream error wrapping and path validation in callers.


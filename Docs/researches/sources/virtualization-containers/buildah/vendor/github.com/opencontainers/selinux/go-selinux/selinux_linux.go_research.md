# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-027804-4b4753a54e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- **Purpose:** Package-level docs for `selinux`; shows intended high-level usage (`EnforceMode` + `SetEnforceMode`).
- **Important symbols/config:** Declares package `selinux`; no runtime logic.
- **Dependencies:** None beyond Go doc conventions.
- **Integration role:** Entry-point documentation for vendored SELinux API used by container tooling.
- **Risks:** Example implies mutating global SELinux mode, which is privileged and system-wide.
- **Study notes:** Use this as semantic intent for the rest of the package: “high-level interface” wrapper over OS-specific internals.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- **Purpose:** Public API surface for SELinux operations (labels, contexts, MCS/MLS, enforcement mode, container labels).
- **Important symbols/config:**
  - Mode constants: `Enforcing`, `Permissive`, `Disabled`.
  - Category controls: `maxCategory`, `DefaultCategoryRange`, mutable `CategoryRange`, `SetCategoryRange`.
  - Public errors: `ErrMCSAlreadyExists`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrNotTGLeader`, etc.
  - `Context` type (`map[string]string`) and helpers (`Get`, `NewContext`).
- **Dependencies:** Mostly thin wrappers around lower-level functions implemented in platform files (`selinux_linux.go` / `selinux_stub.go`).
- **Integration role:** Stable, cross-file contract consumed by callers (Buildah and other container runtimes) while hiding Linux-specific details.
- **Risks:**
  - Global mutable `CategoryRange` can affect later label allocation behavior process-wide.
  - Many APIs require thread affinity (`runtime.LockOSThread`) but only documented, not enforced.
  - Deprecated API remains exposed; callers may rely on soon-removable behavior.
- **Study notes:** Treat this file as the compatibility facade; trace behavior by following each wrapper into Linux/stub implementations.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- **Purpose:** Linux implementation of SELinux operations: procfs/selinuxfs I/O, xattr labeling, MLS/MCS math, context resolution, and container label allocation.
- **Important symbols/config:**
  - Paths/config: `selinuxfsMount`, `selinuxConfig`, `contextFile`, `policyRoot()`.
  - State: `selinuxState` (`mcsList`, enable cache), `loadLabels` (`sync.OnceValue`), `privContainerMountLabel`.
  - Core helpers: `openProcThreadSelf`, `openProcSelf`, `openProcPid` (path-safe re-open via `pathrs-lite`).
  - Label lifecycle: `reserveLabel`/`releaseLabel`, `uniqMcs`, `addMcsProc`, `addMcs`.
  - MLS/level parsing: `parseLevelItem`, `rangeStrToMLSRange`, `calculateGlbLub`.
  - Context lookup chain: user contexts -> default contexts -> failsafe (`getDefaultContextFromReaders`).
- **Dependencies:**
  - `golang.org/x/sys/unix` for syscalls/xattrs/sockopts/statfs.
  - `pathrs-lite` + `procfs` for safer `/proc` path handling.
  - `pwalkdir` for recursive relabel walk.
  - Standard libs (`os/user`, `math/big`, `sync`, etc.).
- **Integration role:** This is the real behavior behind public APIs; directly governs how containers get SELinux process/mount labels and how relabeling is executed.
- **Risks:**
  - `pidLabel` returns `("", nil)` on open failure, potentially masking errors.
  - Global/cached state (`enabledSet`, `loadLabels`, `CategoryRange`) can complicate tests and dynamic reconfiguration.
  - Recursive relabel (`chcon`/`rchcon`) is destructive if misused; safeguards exist but are path-list based.
  - `uniqMcs` uses pseudo-random category picks; collision handling is retry-based.
- **Study notes:** Focus first on call chains from facade methods to here; then validate error paths around procfs access, context verification, and MCS reservation consistency.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- **Purpose:** Non-Linux build stub (`//go:build !linux`) providing no-op/default implementations.
- **Important symbols/config:** Mirrors Linux function set so API compiles cross-platform.
- **Dependencies:** None significant; no syscalls.
- **Integration role:** Enables consumers to import the package on non-Linux without build failures.
- **Risks:**
  - Silent success/no-op behavior (`nil` errors, empty labels) can hide SELinux expectations in cross-platform tests.
  - Behavior divergence vs Linux is large; logic validated on macOS/Windows may be misleading.
- **Study notes:** Use only for portability context; never infer SELinux runtime semantics from this file.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- **Purpose:** Robust xattr read helpers for label retrieval (`getxattr`, `lgetxattr`) with EINTR retry and ERANGE resize handling.
- **Important symbols/config:** `lgetxattr`, `getxattr`, and syscall wrappers `doLgetxattr`, `dogetxattr`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Utility layer used by Linux label-read functions (`fileLabel`, `lFileLabel`) in `selinux_linux.go`.
- **Risks:**
  - Standard syscall-level failure surface (permission, missing attr/path, filesystem support).
  - Buffer-resize loop depends on kernel-reported sizes; correct here but still syscall-sensitive.
- **Study notes:** Small but critical correctness piece; confirms package handles variable-size xattrs and interrupted syscalls safely.


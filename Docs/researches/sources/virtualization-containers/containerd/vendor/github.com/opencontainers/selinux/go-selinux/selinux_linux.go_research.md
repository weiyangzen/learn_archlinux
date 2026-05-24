# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go

Source group: `group-028943-c9316887b8dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/doc.go`
- **Purpose:** Package-level doc for `selinux`; shows intended high-level use (`EnforceMode` check + `SetEnforceMode`).
- **Important symbols/config:** Imports `github.com/opencontainers/selinux/go-selinux`; references exported constants `Enforcing`.
- **Dependencies:** None beyond Go doc/package declaration.
- **Integration role:** Entry-point documentation for vendored SELinux helper API used by container runtime code.
- **Risks:** Example is minimal and omits thread-affinity caveats that apply to some label-setting APIs.
- **Study notes:** Treat this file as API orientation only; behavior is implemented in `selinux.go` + platform files.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/selinux.go`
- **Purpose:** Public API surface and shared constants/errors; delegates real work to OS-specific implementations.
- **Important symbols/config:**
  - Mode constants: `Enforcing=1`, `Permissive=0`, `Disabled=-1`.
  - MCS config: `maxCategory=1024`, `DefaultCategoryRange`, mutable global `CategoryRange`.
  - Error contract: `ErrMCSAlreadyExists`, `ErrEmptyPath`, `ErrInvalidLabel`, `ErrIncomparable`, `ErrLevelSyntax`, `ErrContextMissing`, `ErrVerifierNil`, `ErrNotTGLeader`.
  - Core type: `Context map[string]string`.
  - Container label helpers: `ContainerLabels`, `InitContainerLabels`, `KVMContainerLabels`, `PrivContainerMountLabel`.
- **Dependencies:** Only `errors` here; relies on same-package private functions implemented in `*_linux.go` / `*_stub.go`.
- **Integration role:** Stable façade consumed by containerd/runc-style code for file/process labels, MCS management, context validation, and relabeling.
- **Risks:**
  - Several APIs are thread-sensitive (`SetExecLabel`, `SetTaskLabel`, `SetSocketLabel`, `SetFSCreateLabel`, `SetKeyLabel`) and require caller `runtime.LockOSThread`.
  - Global mutable state (`CategoryRange`, reserved labels) can create cross-call coupling if used carelessly.
- **Study notes:** This file is the contract; verify semantics by matching each wrapper to linux implementation before changing caller behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/selinux_linux.go`
- **Purpose:** Linux implementation of SELinux operations: detect SELinux availability, read/write proc attrs, manage xattrs, allocate MCS labels, compute MLS range relations, relabel trees, and resolve default contexts.
- **Important symbols/config:**
  - Files/paths: `selinuxConfig=/etc/selinux/config`, `selinuxfsMount=/sys/fs/selinux`, `contextFile=/usr/share/containers/selinux/contexts`, policy fallback under `.../contexts/lxc_contexts`.
  - State/cache: `selinuxState` with `mcsList`, enabled cache, `selinuxfs` cache (`sync.Once` + mutex).
  - Context math types: `level`, `mlsRange`; parser helpers `parseLevelItem`, `rangeStrToMLSRange`, `calculateGlbLub`.
  - Label lifecycle: `loadLabels`, `containerLabels`, `addMcs`, `uniqMcs`, `reserveLabel`, `releaseLabel`.
  - Relabeling: `chcon` + `rchcon` with explicit protected path denylist.
  - Context lookup: `getDefaultContextWithLevel` via per-user and global context files.
- **Dependencies:**
  - `golang.org/x/sys/unix` for syscalls/xattrs/socket opts.
  - `pathrs-lite` + `procfs` for safer `/proc` path handling/reopen semantics.
  - `github.com/opencontainers/selinux/pkg/pwalkdir` for recursive walk/relabel.
  - Standard libs: `os`, `filepath`, `bufio`, `bytes`, `math/big`, `crypto/rand`, etc.
- **Integration role:** Core engine behind exported API; this is the behavior container runtimes actually execute on Linux hosts.
- **Risks:**
  - `pidLabel` returns `("", nil)` when `openProcPid` fails, which can silently hide lookup failures.
  - `execLabel()` reads `"exec"` while setter writes `"attr/exec"`; path inconsistency is suspicious and worth verification against `/proc/thread-self` layout.
  - `uniqMcs` loops until unique MCS is found; with constrained `CategoryRange` or heavy contention, latency can increase.
  - `chcon` denylist reduces catastrophic relabel risk, but incorrect caller paths can still produce partial relabel behavior under concurrent file deletion.
  - Security assumptions rely on kernel support level for safe reopen/openat2 semantics noted in comments.
- **Study notes:**
  - Trace call flow from `ContainerLabels` through `label()/loadLabels()/addMcs()` to understand per-container MCS isolation.
  - Review `copyLevel` and `mcsDelete/mcsAdd` interactions for reservation correctness under concurrent use.
  - Validate proc attr path usage and error-handling conventions before downstream changes.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/selinux_stub.go`
- **Purpose:** Non-Linux build stub (`!linux`) that preserves API shape with no-op/default behavior.
- **Important symbols/config:** Mirrors nearly all internal hooks; returns neutral values (`false`, `Disabled`, empty strings, `nil` errors).
- **Dependencies:** Build tags only; no external packages.
- **Integration role:** Enables cross-platform compilation of consumers without conditional code at call sites.
- **Risks:**
  - Silent success (`nil`) on many operations can mask logic bugs in tests run on non-Linux systems.
  - Behavior divergence from Linux is large; portability tests must avoid assuming enforcement/label effects.
- **Study notes:** For correctness testing, run SELinux behavior tests on Linux with SELinux enabled; stubs are compile-time compatibility, not functional simulation.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/go-selinux/xattrs_linux.go`
- **Purpose:** Robust xattr read helpers (`getxattr`, `lgetxattr`) with retry/resize loops.
- **Important symbols/config:**
  - Starts with 128-byte buffer, handles `ERANGE` by probing exact size with zero-length buffer.
  - Retries `Getxattr`/`Lgetxattr` on `EINTR`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Low-level utility used by label read paths (`fileLabel`, `lFileLabel`) in Linux implementation.
- **Risks:**
  - Correctness depends on expected Linux xattr syscall semantics; unusual FS behavior may still return transient errors.
  - Error handling intentionally uses raw unix errors (`nolint:errorlint`), so callers must use `errors.Is` carefully.
- **Study notes:** This file is narrowly scoped and reliable; most SELinux label bugs are likely above this layer (path selection, policy, or caller threading).


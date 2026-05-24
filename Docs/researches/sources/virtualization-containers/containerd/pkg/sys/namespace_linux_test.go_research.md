# Research: sources/virtualization-containers/containerd/pkg/sys/namespace_linux_test.go

Source group: `group-028550-4110dc51ed06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/sys/eintr_unix.go`
- **Purpose**: Provides `IgnoringEINTR`, a retry wrapper for syscalls/functions interrupted by signals (`EINTR`) on non-Windows builds.
- **Important symbols/config**: `IgnoringEINTR(fn func() error) error`; build tag `!windows`; compares errors to `unix.EINTR`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Used by low-level syscall paths (e.g., pidfd wait paths) to make signal-interrupted waits robust.
- **Risks**: Infinite retry if wrapped function persistently returns `EINTR`; caller must ensure operation can eventually complete/fail differently.
- **Study notes**: File is copied/adapted from Go runtime patterns; rationale references real-world EINTR cases despite `SA_RESTART`.

### `sources/virtualization-containers/containerd/pkg/sys/filesys_unix.go`
- **Purpose**: Unix implementation of `MkdirAllWithACL`; simple wrapper over `os.MkdirAll`.
- **Important symbols/config**: `MkdirAllWithACL(path, perm)`.
- **Dependencies**: Go `os`.
- **Integration role**: Keeps cross-platform API stable while Windows variant applies explicit ACL logic.
- **Risks**: No ACL specialization on Unix despite function name; behavior is plain POSIX mkdir recursion.
- **Study notes**: Platform split handled via build tag `!windows`.

### `sources/virtualization-containers/containerd/pkg/sys/filesys_windows.go`
- **Purpose**: Windows-specific directory creation that is volume-path aware and can apply explicit SDDL ACLs.
- **Important symbols/config**:
  - `SddlAdministratorsLocalSystem` (`BA` + `SY` full access, inheritable).
  - `volumePath` regex for `\\?\Volume{...}` roots.
  - `MkdirAllWithACL`, `MkdirAll`, internal `mkdirall`, `mkdirWithACL`, `fixRootDirectory`, `makeSecurityAttributes`.
- **Dependencies**: `os`, `syscall`, `unsafe`, `golang.org/x/sys/windows`, internal `lazyregexp`.
- **Integration role**: Replaces standard `os.MkdirAll` semantics where Windows edge cases (volume roots, DACL setup) matter.
- **Risks**:
  - Regex may not match all valid volume-string variants.
  - Recursive logic is copied from stdlib and must be kept aligned with upstream behavior.
  - ACL creation failures surface as `PathError`; permission model tightly coupled to SDDL constant.
- **Study notes**: Intentionally mirrors stdlib behavior plus ACL/path fixes; designed as drop-in for Windows callers.

### `sources/virtualization-containers/containerd/pkg/sys/namespace_linux.go`
- **Purpose**: Exposes helper to resolve the owning user namespace FD for an arbitrary namespace FD (`NS_GET_USERNS` ioctl).
- **Important symbols/config**: `GetUsernsForNamespace(fd uintptr) (*os.File, error)`.
- **Dependencies**: `golang.org/x/sys/unix`, `syscall`, `os`, `fmt`.
- **Integration role**: Enables namespace ownership introspection for namespace/userns logic and tests.
- **Risks**: Returns an open FD that caller must close; ioctl availability/permissions kernel-dependent.
- **Study notes**: Uses raw syscall wrapper (`unix.Syscall`) and wraps errno with context.

### `sources/virtualization-containers/containerd/pkg/sys/namespace_linux_test.go`
- **Purpose**: Validates `GetUsernsForNamespace` using real namespace manipulation.
- **Important symbols/config**:
  - Root-required, kernel >= 4.9 guard.
  - Uses `UnshareAfterEnterUserns` to create a process with new user/net namespace, bind-mounts netns, then checks inode relationships.
  - Helper `getInode`.
- **Dependencies**: `pkg/kernelversion`, `continuity/testutil`, `testify/require`, `x/sys/unix`.
- **Integration role**: Confirms ioctl path correctness and parent-userns traversal behavior.
- **Risks**: Privileged/integration-style test; kernel/environment variability can affect stability.
- **Study notes**: Good example of inode-based namespace identity assertions via `/proc/<pid>/ns/*`.

### `sources/virtualization-containers/containerd/pkg/sys/oom_linux.go`
- **Purpose**: Linux OOM score adjustment/getter utilities via `/proc/<pid>/oom_score_adj`.
- **Important symbols/config**:
  - Constants: `OOMScoreAdjMin=-1000`, `OOMScoreAdjMax=1000`.
  - `AdjustOOMScore` (clamps input), `SetOOMScore` (strict range), `GetOOMScoreAdj`, `runningPrivileged`.
  - Permission behavior: silently returns `nil` on permission error when unprivileged or in userns.
- **Dependencies**: `os`, `strconv`, `strings`, `fmt`, `x/sys/unix`, `github.com/moby/sys/userns`.
- **Integration role**: Lets containerd tune OOM killer preference for target processes.
- **Risks**:
  - Silent no-op on certain permission failures can hide ineffective tuning.
  - `GetOOMScoreAdj` cannot distinguish “unset” from explicit `0`.
- **Study notes**: API intentionally balances strict validation (`Set`) with convenience (`Adjust`).

### `sources/virtualization-containers/containerd/pkg/sys/oom_linux_test.go`
- **Purpose**: Tests OOM score set/get semantics and privilege-dependent behavior.
- **Important symbols/config**:
  - Tests positive/negative adjustments, boundaries, and privilege rules.
  - `adjustOom` helper spawns `sleep` process and mutates its OOM score.
  - `waitForPid` polling helper.
- **Dependencies**: `testify/assert,require`, `moby/sys/userns`, `os/exec`.
- **Integration role**: Regression coverage for permission behavior and boundary validation.
- **Risks**:
  - One unprivileged negative-score test is explicitly skipped due to CI instability.
  - `waitForPid` loop has busy-spin goroutine (no sleep/close), acceptable in short tests but inelegant.
- **Study notes**: Demonstrates real-kernel interaction rather than mocking procfs.

### `sources/virtualization-containers/containerd/pkg/sys/oom_unsupported.go`
- **Purpose**: Non-Linux stubs for OOM APIs.
- **Important symbols/config**: build tag `!linux`; `AdjustOOMScore`, `SetOOMScore`, `GetOOMScoreAdj` return success-like defaults; constants set to `0`.
- **Dependencies**: none beyond package scope.
- **Integration role**: Preserves cross-platform compile compatibility.
- **Risks**: Silent no-op behavior may mislead callers on unsupported platforms.
- **Study notes**: Comments mention Windows, but tag covers all non-Linux OSes.

### `sources/virtualization-containers/containerd/pkg/sys/pidfd_linux.go`
- **Purpose**: Detects kernel pidfd support once and caches result.
- **Important symbols/config**:
  - `SupportsPidFD()` with `sync.Once`.
  - `checkPidFD()` probes `PidfdOpen`, `PidfdSendSignal`, and `waitid(P_PIDFD)`, expecting `ECHILD`.
- **Dependencies**: `x/sys/unix`, `containerd/log`, `sync`, `context`, `os`, `errors`, `fmt`.
- **Integration role**: Gatekeeper for features that require modern pidfd-based lifecycle handling (used by unshare flow).
- **Risks**:
  - Global cached result means runtime kernel capability changes aren’t rechecked.
  - Error-level logging on unsupported kernels may be noisy depending on deployment expectations.
- **Study notes**: Encodes minimum effective kernel capability set, not just one syscall presence.

### `sources/virtualization-containers/containerd/pkg/sys/socket_unix.go`
- **Purpose**: Unix local socket listener creation with ownership/permission setup.
- **Important symbols/config**:
  - `CreateUnixSocket`: path length check (`>104`), parent mkdir, unlink stale socket, `net.Listen("unix", path)`.
  - `GetLocalListener`: ensures parent dir ownership via `mkdirAs`, chmod/chown socket to `0660` + requested UID/GID.
  - `mkdirAs` creates dir `0770` then `chown`.
- **Dependencies**: `net`, `os`, `filepath`, `x/sys/unix`, `fmt`.
- **Integration role**: Standardizes daemon IPC socket setup and ACL expectations.
- **Risks**:
  - Fixed 104-byte path limit is conservative/BSD-oriented and may reject valid longer Linux paths.
  - Ownership changes require privileges; failures abort listener.
- **Study notes**: Explicit stale-unlink avoids bind failures from previous crashes.

### `sources/virtualization-containers/containerd/pkg/sys/socket_windows.go`
- **Purpose**: Windows local listener via named pipes.
- **Important symbols/config**: `GetLocalListener(path, uid, gid)` delegates to `winio.ListenPipe`; uid/gid ignored.
- **Dependencies**: `github.com/Microsoft/go-winio`, `net`.
- **Integration role**: Platform equivalent of Unix local IPC endpoint creation.
- **Risks**: Security/options are defaulted (`nil` pipe config), so policy is deferred to winio defaults.
- **Study notes**: Path must follow `\\.\pipe\<name>` format.

### `sources/virtualization-containers/containerd/pkg/sys/unshare_linux.go`
- **Purpose**: Creates a process in a new user namespace and additional requested namespaces, then runs callback against that process.
- **Important symbols/config**:
  - `UnshareAfterEnterUserns(uidMap, gidMap, unshareFlags, f)`.
  - Rejects `CLONE_NEWUSER` in `unshareFlags`; requires `SupportsPidFD`.
  - Mapping parser `parseIDMapping` for `container:host:size`.
  - Process creation path: `startProcessWithUserNamespace` -> locked thread `startProcessWithUsernsLocked`.
  - UID/capability handling: `setresuid` to target host UID, snapshot/restore caps (`Capget/Capset`).
  - Uses `Ptrace`, `Pdeathsig`, `PidFD`; liveness checks with `PidfdSendSignal`.
- **Dependencies**: `x/sys/unix`, `syscall`, `runtime`, `os`, `strconv`, `strings`, `errors`, `fmt`.
- **Integration role**: Core primitive for namespace operations needing controlled ownership/attribution and robust process lifecycle via pidfd.
- **Risks**:
  - Complex privilege/thread state transitions; failures can leave locked thread intentionally unrecovered.
  - Current mapping parser supports only one mapping entry (explicit TODO).
  - Depends on modern kernel pidfd and clone features; portability limited.
- **Study notes**: Strong cleanup strategy (SIGKILL + `waitid`) and explicit child-alive verification reduce PID reuse races.

### `sources/virtualization-containers/containerd/pkg/sys/unshare_linux_test.go`
- **Purpose**: Integration tests for unshare/userns behavior and failure modes.
- **Important symbols/config**:
  - Root-required, kernel >= 5.10.
  - Cases: invalid inclusion of `CLONE_NEWUSER`, success path with namespace inode assertions + map file contents, killed-child handling, invalid flags, ownership via `NS_GET_OWNER_UID`.
  - Helper `getNamespaceInode`.
- **Dependencies**: `pkg/kernelversion`, `continuity/testutil`, `testify/require`, `x/sys/unix`.
- **Integration role**: Verifies functional contract of `UnshareAfterEnterUserns` across lifecycle and ownership semantics.
- **Risks**: Highly environment-dependent privileged tests; sensitive to kernel behavior and containerized CI constraints.
- **Study notes**: Ownership assertion (`NS_GET_OWNER_UID == mapped host UID`) is key evidence for intended UID attribution design.


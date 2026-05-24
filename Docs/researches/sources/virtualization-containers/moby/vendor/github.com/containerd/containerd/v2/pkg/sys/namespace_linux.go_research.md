# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/namespace_linux.go

Source group: `group-033198-9017dc64b8e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/eintr_unix.go`
- **Purpose:** Provides `IgnoringEINTR(fn)` utility to retry syscalls/functions interrupted by signals (`EINTR`) on non-Windows.
- **Important symbols/config:** Build tag `!windows`; function loops until error is not `unix.EINTR`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Shared low-level reliability helper used by pidfd/wait paths and any syscall wrappers that must be resilient to signal interruption.
- **Risks:** If `fn` persistently returns `EINTR`, loop can spin indefinitely; caller must ensure operation can eventually complete/fail differently.
- **Study notes:** File explicitly mirrors Go runtime-era EINTR handling rationale; useful when auditing signal-safety behavior.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/filesys_unix.go`
- **Purpose:** Unix implementation of `MkdirAllWithACL`, currently a thin wrapper around `os.MkdirAll`.
- **Important symbols/config:** Build tag `!windows`; no ACL-specific behavior on Unix.
- **Dependencies:** Go stdlib `os`.
- **Integration role:** Keeps cross-platform API surface consistent with Windows-specific ACL-aware implementation.
- **Risks:** Name implies ACL handling, but Unix path does not apply ACL logic beyond mode bits.
- **Study notes:** This abstraction mainly exists for call-site portability, not extra Unix functionality.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/filesys_windows.go`
- **Purpose:** Windows-specific directory creation with volume-path awareness and explicit security descriptor (SDDL) ACLs.
- **Important symbols/config:** `SddlAdministratorsLocalSystem`; `volumePath` regex; `MkdirAllWithACL`, `MkdirAll`, `mkdirall`, `mkdirWithACL`, `fixRootDirectory`, `makeSecurityAttributes`.
- **Dependencies:** `golang.org/x/sys/windows`, `syscall`, `unsafe`, stdlib `os`, internal `lazyregexp`.
- **Integration role:** Ensures daemon/runtime directories are created with admin+SYSTEM access and Windows path edge-case compatibility.
- **Risks:** ACL hardcoded to admins/SYSTEM can exclude expected service identities; recursive logic copied from stdlib may drift from upstream behavior; regex assumptions for volume GUID format are strict.
- **Study notes:** This is effectively a forked `os.MkdirAll` path with DACL injection; compare with current Go/windows behavior during upgrades.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/namespace_linux.go`
- **Purpose:** Exposes `GetUsernsForNamespace(fd)` to fetch owning user namespace FD for a namespace FD via `ioctl`.
- **Important symbols/config:** Uses `unix.NS_GET_USERNS` and raw `unix.Syscall(SYS_IOCTL, ...)`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`, `syscall`, `fmt`.
- **Integration role:** Supports namespace/userns introspection workflows in Linux container runtime paths.
- **Risks:** Caller must close returned `*os.File`; raw syscall usage has less type safety; requires kernel support and permissions.
- **Study notes:** Returned file name is synthetic `/proc/<pid>/fd/<fd>` for observability, not path-based reopening logic.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/oom_linux.go`
- **Purpose:** Linux OOM score management utilities (`AdjustOOMScore`, `SetOOMScore`, `GetOOMScoreAdj`).
- **Important symbols/config:** `OOMScoreAdjMin=-1000`, `OOMScoreAdjMax=1000`; writes to `/proc/<pid>/oom_score_adj`.
- **Dependencies:** stdlib `os`, `fmt`, `strconv`, `strings`; `golang.org/x/sys/unix`; `github.com/moby/sys/userns`.
- **Integration role:** Lets runtime tune kill preference for processes (e.g., protect critical daemons or deprioritize workloads).
- **Risks:** Permission-denied writes may be silently ignored in non-privileged/userns cases (returns `nil`), potentially hiding policy misconfiguration; race if target PID exits.
- **Study notes:** `AdjustOOMScore` clips values, while `SetOOMScore` enforces strict range.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/oom_unsupported.go`
- **Purpose:** Non-Linux stubs for OOM functions to keep API portable.
- **Important symbols/config:** Build tag `!linux`; constants set to `0`; all functions return success/zero.
- **Dependencies:** None beyond package scope.
- **Integration role:** Avoids compile-time conditionals in callers by providing no-op implementations.
- **Risks:** Silent no-op behavior can mislead callers/tests into believing OOM tuning happened on unsupported OSes.
- **Study notes:** Comments mention Windows, but build tag covers all non-Linux platforms.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/pidfd_linux.go`
- **Purpose:** Detects kernel pidfd feature support once per process (`SupportsPidFD` + `checkPidFD`).
- **Important symbols/config:** Package globals `pidfdSupported`, `pidfdSupportedOnce`; checks `PidfdOpen`, `PidfdSendSignal`, `Waitid(P_PIDFD)` expecting `ECHILD`.
- **Dependencies:** `golang.org/x/sys/unix`, `github.com/containerd/log`, stdlib `context`, `os`, `sync`, `errors`, `fmt`.
- **Integration role:** Capability gate for pidfd-dependent logic (notably userns/unshare flow).
- **Risks:** One-time negative result is cached for process lifetime; unusual kernel/seccomp environments may fail probes despite partial support.
- **Study notes:** Probe sequence implicitly targets Linux >=5.4-level usable pidfd stack.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/socket_unix.go`
- **Purpose:** Unix local socket helpers for creating/listening with ownership and permission setup.
- **Important symbols/config:** `CreateUnixSocket`, `GetLocalListener`, `mkdirAs`; path-length guard `>104` for BSD sockaddr limit; chmod `0660`, parent dir `0770`.
- **Dependencies:** stdlib `net`, `os`, `filepath`, `fmt`; `golang.org/x/sys/unix`.
- **Integration role:** Used for daemon IPC endpoint setup with controlled uid/gid and predictable socket replacement.
- **Risks:** Hardcoded 104-byte limit may be conservative on Linux but avoids BSD breakage; unlink-before-listen can remove stale sockets but assumes path is safe/expected.
- **Study notes:** `mkdirAs` only `chown`s newly-created directories, not existing ones.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/socket_windows.go`
- **Purpose:** Windows local IPC listener via named pipes.
- **Important symbols/config:** `GetLocalListener(path, uid, gid)` ignores uid/gid and calls `winio.ListenPipe`.
- **Dependencies:** `github.com/Microsoft/go-winio`, stdlib `net`.
- **Integration role:** Platform-specific implementation matching Unix function signature for cross-platform call sites.
- **Risks:** Access control depends on `ListenPipe` defaults (`nil` config), not explicit ACL here.
- **Study notes:** Expected path format is `\\.\pipe\<pipename>`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/sys/unshare_linux.go`
- **Purpose:** `UnshareAfterEnterUserns` starts a traced helper process that enters new user namespace plus requested unshare flags, then runs callback with child PID while supervising via pidfd.
- **Important symbols/config:** Rejects `CLONE_NEWUSER` in `unshareFlags`; requires `SupportsPidFD`; parses `uidMap`/`gidMap` via `parseIDMapping` (`container:host:size` single mapping only); uses `SysProcAttr` fields `Cloneflags`, `Unshareflags`, `UidMappings`, `GidMappingsEnableSetgroups`, `Ptrace`, `Pdeathsig`, `PidFD`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`, `syscall`, `errors`, `fmt`, `strconv`, `strings`.
- **Integration role:** Core helper for safely preparing namespace-isolated process context with robust liveness control (pidfd) and cleanup.
- **Risks:** Single-map limitation (`TODO`); process lifecycle is delicate (kill/wait on defer); callback errors may leave transient child state until deferred cleanup; mapping validation allows `size=0` (non-negative check only), which may be invalid in practice depending on kernel behavior.
- **Study notes:** Uses `/proc/self/exe` re-exec pattern and `Ptrace` comment indicates lightweight stop-before-exec orchestration assumptions.


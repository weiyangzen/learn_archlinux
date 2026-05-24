# Research: sources/virtualization-containers/podman/pkg/rootless/rootless_unsupported.go

Source group: `group-034769-9d7bae50e309`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/rootless/rootless.go`
- **Purpose**: Shared/rootless-agnostic helpers for state-file paths, pause-process join retry/cleanup, and ID-map introspection/splitting.
- **Important symbols/config**
  - `GetNamespaceHandlesPath`, `GetPausePidPath`: canonical file locations under `stateDir`.
  - `TryJoinPauseProcess`: tries `TryJoinFromFilePaths` via `pause.pid`, then lock+recheck+delete stale pid file.
  - Cached map readers: `GetAvailableUIDMap`, `GetAvailableGIDMap`, `GetAvailableIDMaps` with `sync.Once`.
  - `MaybeSplitMappings`: splits OCI ID mappings across fragmented available ranges.
- **Dependencies**
  - `github.com/moby/sys/user` (`ParseIDMapFile`, `IDMap`)
  - OCI runtime spec mappings
  - Podman storage `fileutils` and `lockfile`.
- **Integration role**: Provides core logic used by OS-specific rootless implementations (Linux/FreeBSD/unsupported) and mapping preparation for runtime/userns setup.
- **Risks**
  - `MaybeSplitMappings` assumes sorted/valid `availableMappings` semantics internally.
  - Silent stale-file cleanup in `TryJoinPauseProcess` can hide repeated underlying join failures.
- **Study notes**
  - `TryJoinPauseProcess` only acts when `ns_handles` does **not** exist.
  - Map parsing is process-local cached once; runtime map changes won’t be re-read.

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_freebsd.c`
- **Purpose**: Capture inherited file descriptors at process startup on FreeBSD.
- **Important symbols/config**
  - Constructor `init()` scans `/dev/fd`.
  - `is_fd_inherited(int fd)` queries recorded fd bitmap.
- **Dependencies**: libc dir iteration (`opendir/readdir`), `fd_set` macros.
- **Integration role**: Supports Go-side `IsFdInherited` for fd lifecycle decisions during reexec/fork flows.
- **Risks**
  - Constructor hard-exits on allocation failure.
  - Depends on `/dev/fd` behavior/availability.
- **Study notes**
  - Tracks FDs opened **before** Go runtime activity, mirroring Linux strategy.

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_freebsd.go`
- **Purpose**: FreeBSD+cgo stub layer; exposes API compatibility while declaring rootless namespace features unsupported.
- **Important symbols/config**
  - Most functions return fixed unsupported errors/sentinels (`-1`, `false`).
  - `IsFdInherited` bridges to C `is_fd_inherited`.
- **Dependencies**: `idtools` type compatibility, C shim.
- **Integration role**: Keeps package buildable on FreeBSD while clearly disabling Linux-specific rootless namespace behavior.
- **Risks**
  - Callers must handle “unsupported” paths correctly; otherwise behavior may degrade unexpectedly.
- **Study notes**
  - `ConfigurationMatches` returns `true,nil` (no-op semantics).

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_linux.c`
- **Purpose**: Low-level rootless engine: userns/mountns join/reexec, pause process lifecycle, namespace-handle persistence, pre-exec hooks, fd inheritance, signal-safe process transitions.
- **Important symbols/config**
  - Namespace handle path/lock flow: `get_ns_handles`, `set_ns_handles`, `acquire_ns_handles_lock`, `save_ns_handles`, `get_and_save_ns_handles_with_lock`.
  - Reexec paths: `reexec_in_user_namespace`, `reexec_userns_join`, `reexec_in_user_namespace_wait`.
  - Pause flow: `_PODMAN_PAUSE`, `create_pause_process`, `do_pause`, stale PID checks.
  - Hook flow: `/usr/libexec/podman/pre-exec-hooks`, `/etc/containers/pre-exec-hooks`, optional `PODMAN_PREEXEC_HOOKS_DIR`, gated by `/etc/containers/podman_preexec_hooks.txt`.
  - Socket activation env carryover: `LISTEN_PID/FDS/FDNAMES`.
  - Shortcut join during constructor via `XDG_RUNTIME_DIR/libpod/tmp/ns_handles` then fallback `pause.pid`.
- **Dependencies**
  - Linux syscalls/APIs: `clone`, `setns`, `open_by_handle_at`, `name_to_handle_at`, `prctl`, `/proc`.
  - Filesystem locking (`flock`) and atomic-ish rename fallback.
- **Integration role**: Implements the privileged transitions called from Go (`import "C"`), including race handling and fallback strategy for different kernels/seccomp conditions.
- **Risks**
  - Highly sensitive to kernel features and container/seccomp constraints (`EOPNOTSUPP`, `EPERM`, `ENOSYS` branches).
  - Constructor performs substantial logic (hooks, join shortcut), so startup side effects are non-trivial.
  - Environment-variable protocol is critical; drift can break parent/child coordination.
- **Study notes**
  - `PODMAN_NO_PAUSE_PROCESS` path currently forces `ns_handles` unlink + `EOPNOTSUPP` fallback behavior.
  - Stale `pause.pid` detection checks for `_PODMAN_PAUSE=1` in `/proc/<pid>/environ`.

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_linux.go`
- **Purpose**: High-level Go orchestration for Linux rootless mode around C reexec primitives, uid/gid mapping setup, and signal proxying.
- **Important symbols/config**
  - Init sync with C join shortcut: reads `C.rootless_uid/gid`, sets `_CONTAINERS_*` env when already joined.
  - `IsRootless`: uses `unshare.IsRootless()` plus `GetRootlessUID()>0`.
  - Mapping pipeline: `GetConfiguredMappings`, `copyMappings`, `tryMappingTool(newuidmap/newgidmap)`, single-ID fallback.
  - Entry points: `BecomeRootInUserNS`, `joinUserAndMountNS`, `TryJoinFromFilePaths`.
  - Signal forwarding: `waitAndProxySignalsToChild`.
- **Dependencies**
  - Podman/storage: `unshare`, `idtools`, `mount`.
  - Linux/sys: `golang.org/x/sys/unix`.
  - Cap checks: `github.com/moby/sys/capability`.
- **Integration role**: Main Go API used by callers; bridges policy/validation/logging with C runtime namespace operations.
- **Risks**
  - Mapping setup depends on system tools/permissions (`newuidmap/newgidmap`, setuid/filecaps).
  - Race handling around pause pid and reexec sync is subtle (byte protocol over socketpair).
  - Broad signal proxying can affect embedding contexts if assumptions change.
- **Study notes**
  - Warns when `/` is not a shared mount outside containers.
  - Handles `b[0]=='2'` as “lost race writing pause pid; attempt join existing namespace”.

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_test.go`
- **Purpose**: Unit tests for path helpers and `MaybeSplitMappings` behavior.
- **Important symbols/config**
  - Validates `GetNamespaceHandlesPath`/`GetPausePidPath`.
  - Exercises mapping split cases: fragmented ranges, contiguous range, unavailable range fallback, per-ID fragmentation.
- **Dependencies**: `testing`, `testify/assert`, OCI `spec`, `moby/sys/user`.
- **Integration role**: Guards deterministic behavior of mapping transformation logic used before runtime/userns setup.
- **Risks**
  - Focused coverage only; does not test C-go/Linux reexec paths or locking/race paths.
- **Study notes**
  - Confirms contract: when requested host range is unavailable, function returns original mappings unchanged.

---

### `sources/virtualization-containers/podman/pkg/rootless/rootless_unsupported.go`
- **Purpose**: Non-Linux/FreeBSD or non-cgo fallback implementation.
- **Important symbols/config**
  - `IsRootless` based on `os.Geteuid()!=0` (with Windows `-1` guard).
  - Namespace/join/mapping APIs return “not supported”.
  - `IsFdInherited` always `false`.
- **Dependencies**: minimal (`os`, `errors`, `idtools` types).
- **Integration role**: Compile-time compatibility layer ensuring API availability across unsupported targets.
- **Risks**
  - Consumers must branch on unsupported errors to avoid assuming rootless features exist.
- **Study notes**
  - `ConfigurationMatches` is permissive (`true,nil`) even when full functionality is absent.


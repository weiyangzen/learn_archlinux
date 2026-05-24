# Research: sources/virtualization-containers/runc/libcontainer/internal/userns/usernsfd_linux_test.go

Source group: `group-037040-8aa03dc26828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/libcontainer/internal/userns/doc.go`
- **Purpose**: Declares `internal/userns` as the package for Linux user-namespace helper logic.
- **Important symbols/configuration**: Package doc only; no runtime symbols.
- **Dependencies**: None directly.
- **Integration role**: Entry-point documentation for helpers used by other `libcontainer` internals when handling user namespace mappings and handles.
- **Risks**: No functional risk here; risk is only documentation drift if behavior changes elsewhere.
- **Study notes**: Treat this as a package boundary marker; actual behavior is in `userns_maps_linux.*` and `usernsfd_linux.go`.

### `sources/virtualization-containers/runc/libcontainer/internal/userns/userns_maps_linux.c`
- **Purpose**: cgo helper that forks a child, joins a target user namespace via `setns(CLONE_NEWUSER)`, reads a file (typically `/proc/self/{uid_map,gid_map}`), and streams bytes back through a pipe.
- **Important symbols/configuration**:
  - `bail(pipefd, fmt, ...)`: writes formatted error to error pipe and `exit(1)`.
  - `spawn_userns_cat(userns_path, path, outfd, errfd)`: parent returns child PID; child executes namespace-join + file copy path.
  - Build tag `//go:build linux`.
- **Dependencies**: libc/syscalls (`fork`, `open`, `setns`, `read`, `write`, `close`, `exit`), Linux namespace semantics.
- **Integration role**: Implements the “slow path” used by Go code when direct `/proc/<pid>/*id_map` access is unavailable.
- **Risks**:
  - Async-signal-safety claim is partially aspirational (`vdprintf`/`exit` are used); still likely acceptable in this constrained fork-child path.
  - No `wait` here by design; parent must reap child (handled in Go).
  - Large map files are streamed safely in chunks, but all errors are fatal in child.
- **Study notes**: Key design constraint is “do not return into forked Go runtime”; child always `exit(...)`.

### `sources/virtualization-containers/runc/libcontainer/internal/userns/userns_maps_linux.go`
- **Purpose**: Reads UID/GID mappings for a user namespace, using fast direct `/proc/<pid>/uid_map|gid_map` reads when possible, else namespace-join helper process.
- **Important symbols/configuration**:
  - `parseIdmapData([]byte)`: parses lines formatted as `containerID hostID size` into `[]configs.IDMap`.
  - `spawnUserNamespaceCat(nsPath, path)`: Go wrapper around C `spawn_userns_cat`, with stdout/error pipes and child `Wait()`.
  - `GetUserNamespaceMappings(nsPath)`: main API returning `(uidMap, gidMap, error)`.
  - `IsSameMapping(a,b)`: strict ordered equality check (no normalization/merge logic).
  - Fast-path detection via exact `fmt.Sscanf("/proc/%d/ns/user%c", ...)` match.
- **Dependencies**: `os`, `io`, `bufio`, `bytes`, `unsafe`, cgo, `configs.IDMap`, `logrus`.
- **Integration role**: Core mapping introspection utility likely consumed by idmapped-mount and namespace reconciliation logic.
- **Risks**:
  - `IsSameMapping` is intentionally order-sensitive; semantically equivalent reordered/split maps compare unequal.
  - Fast-path parse is strict by format; non-canonical namespace paths always fall back.
  - Slow path depends on cgo + Linux namespace permissions.
- **Study notes**: This file is the control plane: choose path, collect bytes, parse mappings, and provide deterministic errors.

### `sources/virtualization-containers/runc/libcontainer/internal/userns/usernsfd_linux.go`
- **Purpose**: Creates and caches reusable user-namespace file handles (`/proc/<pid>/ns/user`) for requested UID/GID mapping sets.
- **Important symbols/configuration**:
  - `type Mapping { UIDMappings, GIDMappings []configs.IDMap }`.
  - `Mapping.id()`: canonical cache key; order-insensitive via sorted `container:host:size` strings.
  - `type Handles { m sync.Mutex; maps map[string]*os.File }`.
  - `Handles.Get(req)`: cache lookup; on miss calls `spawnProc`, opens `/proc/<pid>/ns/user`, caches, returns duplicated fd.
  - `spawnProc(req)`: `os.StartProcess("/proc/self/exe", ["runc","--help"], SysProcAttr{CLONE_NEWUSER, mappings, Ptrace:true, GidMappingsEnableSetgroups:false})`.
  - `dupFile`: duplicates cached fd via `F_DUPFD_CLOEXEC`.
  - `Release`: closes cached files and clears map.
- **Dependencies**: `syscall`, `golang.org/x/sys/unix`, `os`, `sync`, `sort`, `strings`, `logrus`, `configs.IDMap`.
- **Integration role**: Performance/ergonomics layer for callers needing repeated nsfds for equivalent mappings without keeping helper processes alive.
- **Risks**:
  - Requires privileges/correct kernel behavior for userns + mappings; unprivileged mapping scenarios are explicitly not fully handled (`newuidmap` note).
  - Uses `Ptrace` trick to avoid full exec target overhead; could be sensitive to seccomp/LSM/policy environments.
  - Cache key normalizes order only, not segment coalescing; equivalent-but-different map decomposition yields different cache entries.
- **Study notes**: Design trades process lifetime for fd lifetime: helper process is killed quickly, nsfd remains valid and duplicable.

### `sources/virtualization-containers/runc/libcontainer/internal/userns/usernsfd_linux_test.go`
- **Purpose**: Benchmarks raw `spawnProc` cost under root.
- **Important symbols/configuration**:
  - `BenchmarkSpawnProc`.
  - Root guard: skips when `os.Geteuid() != 0`.
  - Uses 5 UID + 5 GID mappings (comment notes newer kernels may allow more).
  - Cleanup kills and waits all spawned processes.
- **Dependencies**: Go `testing`, `os`, `configs.IDMap`.
- **Integration role**: Performance signal for expensive mapping-process creation path, independent of cache behavior in `Handles.Get`.
- **Risks**:
  - Benchmark validity depends on host kernel/userns config and root access.
  - It tests spawn only, not end-to-end nsfd caching or mapping-read flow.
- **Study notes**: Useful for comparing optimization ideas in `spawnProc`, but not a correctness test suite.


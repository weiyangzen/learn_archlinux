# Research: sources/virtualization-containers/runc/internal/sys/verify_inode_unix.go

Source group: `group-037028-5b20931c1f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/internal/sys/doc.go`
- **Purpose**: Package-level scope note for `internal/sys`; defines it as the place for Linux helpers that are more complex than thin syscall wrappers.
- **Important symbols/configuration**: Only `package sys` plus guidance on package boundaries (`internal/linux` for basic wrappers; not `libcontainer/utils` or `libcontainer/system`).
- **Dependencies**: None in code; this is architectural documentation.
- **Integration role**: Establishes maintainability rules for where low-level Linux logic should live in runc internals.
- **Risks**: If ignored, helper logic may be scattered across packages, increasing duplication and inconsistent syscall handling.
- **Study notes**: Treat this file as policy: when adding non-trivial Linux behavior, prefer `internal/sys` and justify exceptions explicitly.

### `sources/virtualization-containers/runc/internal/sys/opath_linux.go`
- **Purpose**: Provide ownership/permission helpers that work with `O_PATH` descriptors, which standard `os.File` methods may not support reliably.
- **Important symbols/configuration**:
  - `FchmodFile(f *os.File, mode uint32) error`
    - Primary path: `unix.Fchmodat(fd, "", mode, AT_EMPTY_PATH)` (fchmodat2 behavior).
    - Compatibility fallback for kernels lacking `AT_EMPTY_PATH` support in `fchmodat2`: open `/proc/thread-self/fd/` via `pathrs.ProcThreadSelfOpen` and call `unix.Fchmodat` on numeric fd path.
    - Handles `EINVAL` / `EOPNOTSUPP` as feature-missing cases.
  - `FchownFile(f *os.File, uid, gid int) error`
    - Uses `unix.Fchownat(fd, "", uid, gid, AT_EMPTY_PATH)`.
  - `runtime.KeepAlive(f)` used to keep fd lifetime valid across syscall boundaries.
- **Dependencies**:
  - `golang.org/x/sys/unix` for syscalls/flags.
  - `github.com/opencontainers/runc/internal/pathrs` for safe proc-thread-self fd-dir open.
  - stdlib: `os`, `fmt`, `strconv`, `runtime`.
- **Integration role**: Compatibility shim for permission/ownership changes on internal fd handles (including `O_PATH`) across heterogeneous kernel versions.
- **Risks**:
  - Kernel-version-dependent behavior (fallback path required; potential future syscall semantics changes).
  - Procfs-based fallback relies on `/proc` availability and correct mount visibility.
  - Error mapping relies on current `x/sys/unix` behavior for unsupported flags.
- **Study notes**:
  - Trace where `O_PATH` fds are produced to understand call sites.
  - Confirm expected behavior on kernels before/after Linux 6.6 in tests.

### `sources/virtualization-containers/runc/internal/sys/sysctl_linux.go`
- **Purpose**: Write multiple sysctl keys safely through procfs handles.
- **Important symbols/configuration**:
  - `procfsOpenRoot(proc *procfs.Handle, subpath string, flags int)`:
    - Opens a root-restricted procfs handle then reopens it with desired flags (`pathrs.Reopen`).
  - `WriteSysctls(sysctls map[string]string) error`:
    - Opens one unsafe proc root (`procfs.OpenUnsafeProcRoot`) and reuses it for all writes.
    - Converts sysctl key format from dot notation to proc path (`.` -> `/`), writes to `sys/<keyPath>`.
    - Opens files with `O_WRONLY|O_TRUNC|O_CLOEXEC`.
- **Dependencies**:
  - `github.com/cyphar/filepath-securejoin/pathrs-lite` and `.../procfs` for procfs-safe/open-root operations.
  - `golang.org/x/sys/unix` for open flags.
  - stdlib: `os`, `fmt`, `strings`.
- **Integration role**: Centralized sysctl application logic likely used during container setup/runtime tuning.
- **Risks**:
  - Uses `OpenUnsafeProcRoot`, so correctness depends on trusted environment and call-site assumptions.
  - Iteration over `map` is unordered; if sysctl write ordering matters, behavior is nondeterministic.
  - `defer sysctlFile.Close()` inside loop delays closes until function return (could increase fd usage for large maps).
- **Study notes**:
  - Check callers for expected ordering/dependency between sysctl keys.
  - Evaluate whether per-iteration explicit close would be better for large batches.

### `sources/virtualization-containers/runc/internal/sys/verify_inode_unix.go`
- **Purpose**: Generic inode verification wrapper that gathers inode + filesystem metadata and delegates policy checks.
- **Important symbols/configuration**:
  - `type VerifyInodeFunc func(stat *unix.Stat_t, statfs *unix.Statfs_t) error`
  - `VerifyInode(file *os.File, checkFunc VerifyInodeFunc) error`
    - Calls `unix.Fstat` and `unix.Fstatfs` on fd.
    - Passes both structs to callback for type/fs-specific validation.
    - Uses `runtime.KeepAlive(file)` for fd lifetime safety.
- **Dependencies**:
  - `golang.org/x/sys/unix` for `Fstat`/`Fstatfs`.
  - stdlib: `os`, `fmt`, `runtime`.
- **Integration role**: Shared primitive for security/consistency checks where callers must ensure a file refers to expected inode kind and filesystem.
- **Risks**:
  - Safety depends on callback quality; weak `checkFunc` means weak verification.
  - Error messages include `file.Name()`, which may not uniquely identify fd origin.
- **Study notes**:
  - Review all `VerifyInode` call sites to catalog enforced invariants (device type, fs magic checks, etc.).
  - Good candidate for table-driven tests around callback behavior and syscall error paths.


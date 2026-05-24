# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-037102-2072dd22cae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go`

**Purpose**
- Provides the Linux-only core `/proc` handle API for `pathrs-lite`, focused on safer procfs access under container/mount-attack conditions.
- Creates and validates procfs roots, exposes scoped open/readlink helpers (`/proc`, `/proc/self`, `/proc/thread-self`), and supports fd reopen/path checks.

**Important symbols / configuration**
- `verifyProcHandle`, `verifyProcRoot`: enforce procfs identity via `f_type==PROC_SUPER_MAGIC` and root inode `1`.
- `procfsFeatures.hasSubsetPid` + `getProcfsFeatures()`: probes `fsopen/fsconfig` support for `subset=pid`.
- `newPrivateProcMount`, `clonePrivateProcMount`, `privateProcRoot`, `unsafeHostProcRoot`, `getProcRoot`: layered strategy for obtaining procfs handle with graceful fallback.
- `Handle{Inner,isSubset}`: main abstraction; `isSubset` inferred via missing `uptime`.
- `OpenProcRoot`/`OpenUnsafeProcRoot`: public entrypoints; includes cached subset handle (`getCachedProcRoot`).
- `procfsBase` (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`) + `prefix` and `open`: base-aware lookup and thread-locking for thread-self safety.
- `checkSubpathOvermount`: compares mount IDs to detect overmounts.
- `Readlink`, `ProcSelfFdReadlink`, `CheckProcSelfFdPath`, `ReopenFd`: higher-level secure helpers.
- Test hooks: `hookForce*` variables to force fallback branches in tests.

**Dependencies**
- Syscalls/features: `golang.org/x/sys/unix` (`fsopen`, `fsconfig`, `fsmount`, `open_tree`, `openat`, `Access`, thread id, flags).
- Internal packages: `fd` (fd-safe wrappers), `linux` (feature probes), `gocompat` (`SyncOnceValue`, error wrapping), `assert`, `internal` (security error type).

**Integration role**
- Acts as procfs security boundary used by higher-level secure path resolution/open logic in vendored `filepath-securejoin`.
- Supplies reusable primitives for other modules that need race-resistant procfd operations.

**Risks / caveats**
- Fallback to `unsafeHostProcRoot` is explicitly weaker (host `/proc` can change after checks).
- `CheckProcSelfFdPath` is marked inherently racy.
- `ProcThreadSelf` requires caller discipline: must call returned unlock closer and not share handle across threads.
- Feature-dependent behavior (new mount API/openat2/kernel version) can alter hardening level.

**Study notes**
- Security model is “best available hardening”: private proc mount preferred; clone/fallback otherwise.
- Mount-ID verification is central against overmount/magic-link abuse.
- `subset=pid` is both a hardening signal and a capability gate for caching.

---

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go`

**Purpose**
- Implements `procfsLookupInRoot`, a minimal secure resolver for paths inside an already-validated procfs root, tuned for `O_PATH|O_NOFOLLOW` semantics.

**Important symbols / configuration**
- Fast path with `openat2`:
  - `Resolve`: `RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS`
  - `Flags`: `O_PATH | O_NOFOLLOW | O_CLOEXEC`
- Manual fallback path-walk when `openat2` unavailable:
  - Rejects absolute paths and `..`.
  - Component-by-component `Openat`.
  - Per-step checks: `verifyProcHandle` + `checkSubpathOvermount`.
  - Controlled symlink traversal only for non-final components.
  - Symlink bound via `consts.MaxSymlinkLimit`; absolute symlink targets rejected.

**Dependencies**
- Internal: `fd`, `linux`, `gocompat`, `internal`, `consts`.
- Shared checks from sibling file: `verifyProcRoot`, `verifyProcHandle`, `checkSubpathOvermount`.
- Standard path logic: `path`, `filepath`, `strings`; syscalls via `unix`.

**Integration role**
- Core low-level resolver used by `Handle.lookup` in `procfs_linux.go`; all higher-level `Open*` methods depend on its guarantees.
- Provides compatibility across kernels while preserving similar security intent to openat2 policy.

**Risks / caveats**
- Manual fallback is more complex and easier to regress than openat2 path.
- Explicitly unsupported behaviors (`..`, absolute symlinks, partial lookup semantics) may break unexpected caller inputs.
- Overmount checks rely on mount-id observations at check time; weaker if using unsafe proc root.

**Study notes**
- Design intentionally narrows feature surface to reduce resolver attack surface.
- Good file to audit when evaluating kernel capability downgrade behavior (openat2 absent) and symlink/mount traversal invariants.


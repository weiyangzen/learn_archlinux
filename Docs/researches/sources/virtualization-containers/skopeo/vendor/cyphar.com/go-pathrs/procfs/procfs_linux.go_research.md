# Research: sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-037232-867b79573003`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

### Purpose
Linux-only wrapper around `libpathrs` procfs APIs, exposing a safer Go interface for opening and reading `/proc` paths with explicit base selection (`/proc`, `/proc/self`, `/proc/thread-self`, `/proc/$pid`) and thread-safety handling for thread-local procfs paths.

### Important symbols / configuration
- `ProcBase` + globals:
  - `ProcRoot`, `ProcSelf`, `ProcThreadSelf` choose procfs anchor.
  - `ProcPid(pid int)` constructs `/proc/$pid` base; panics for invalid PID range (`<0` or `>=2^31`).
- `Handle`:
  - Wraps `*os.File` procfs root handle (`inner`), with `Close()`.
  - `fd()` falls back to `libpathrs.ProcDefaultRootFd` when `inner == nil` (library-managed default handle path).
- Open configuration:
  - `OpenOption` mutates `libpathrs.ProcfsOpenHow`.
  - `UnmaskedProcRoot` sets `ProcfsNewUnmasked`.
  - `Open(opts...)` calls `libpathrs.ProcfsOpen`.
- Accessors:
  - `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`, `Readlink`.
  - Shared internal `open(base, path, flags)` handles thread locking for `ProcThreadSelf`.
- `ThreadCloser`:
  - Returned by `OpenThreadSelf`; caller must invoke it after done with file usage (independent of `file.Close()`).

### Dependencies
- Standard: `os`, `runtime`.
- Internal:
  - `cyphar.com/go-pathrs/internal/libpathrs` (core procfs syscalls/flags/types).
  - `cyphar.com/go-pathrs/internal/fdutils` (`MkFile` from raw fd).

### Integration role
Acts as the public procfs safety layer in vendored `go-pathrs`, translating higher-level Go usage into `libpathrs` primitives while enforcing safer patterns:
- explicit procfs base selection,
- controlled fd lifecycle,
- Go runtime thread pinning for `/proc/thread-self`.

### Risks / edge cases
- API panics:
  - `ProcPid` invalid input panics rather than returning error.
  - `OpenRoot/OpenSelf/OpenPid` panic if internal invariant breaks (unexpected non-nil closer).
- Thread pinning misuse:
  - Forgetting `ThreadCloser` from `OpenThreadSelf` can leave goroutine pinned.
- PID reuse hazards:
  - `OpenPid` safety depends on caller discipline (documented constraints).
- Implicit default-root behavior:
  - `fd()<0` path relies on `libpathrs` semantics; TODO comment notes missing explicit validation.
- TODO markers indicate potential future API changes (`fdutils.WithFileFd`-style handling, exposing `open`, default-fd check).

### Study notes
- This file is primarily policy/wrapping; correctness relies heavily on `libpathrs`.
- `open()`’s deferred unlock-on-error logic is key: thread unlock is automatic on failure, manual on success via returned callback.
- `Readlink` avoids manual `O_PATH|O_NOFOLLOW` + `readlinkat` choreography and handles thread-self concerns centrally.


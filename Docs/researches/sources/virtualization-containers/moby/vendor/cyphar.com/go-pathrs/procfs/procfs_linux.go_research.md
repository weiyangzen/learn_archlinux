# Research: sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-032847-fd60a6cba379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

**Purpose**
- Linux-only wrapper (`//go:build linux`) exposing a safer API to access `/proc` paths through `go-pathrs` internals.
- Encapsulates procfs base selection (`/proc`, `/proc/self`, `/proc/thread-self`, `/proc/$pid`) and safe open/readlink helpers.

**Important symbols / configuration**
- `type ProcBase` wraps `libpathrs.ProcBase`.
- Predefined bases:
  - `ProcRoot` (`/proc`)
  - `ProcSelf` (`/proc/self`)
  - `ProcThreadSelf` (`/proc/thread-self`)
- `ProcPid(pid int) ProcBase` validates pid range (`0 <= pid < 2^31`) and panics on invalid values.
- `type Handle` wraps an `*os.File` procfs root handle.
- `Open(opts ...OpenOption)`:
  - Builds `libpathrs.ProcfsOpenHow`.
  - Applies `OpenOption` callbacks.
  - Calls `libpathrs.ProcfsOpen`.
- `UnmaskedProcRoot` option sets `ProcfsNewUnmasked`.
- Open methods:
  - `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`
  - All route through internal `open(base, path, flags)`.
- Threading contract:
  - `OpenThreadSelf` returns `(file, ThreadCloser, error)`.
  - Caller must invoke `ThreadCloser` (unlocks `runtime.LockOSThread`) after file use.
- `Readlink(base, path)` delegates to `libpathrs.ProcReadlinkat`.

**Dependencies**
- Stdlib: `os`, `runtime`.
- Internal packages:
  - `cyphar.com/go-pathrs/internal/libpathrs` (core procfs syscalls/flags/types/default fd)
  - `cyphar.com/go-pathrs/internal/fdutils` (`MkFile` for fd→`*os.File` conversion)

**Integration role**
- Vendor shim layer for Moby to interact with procfs using hardened path-resolution primitives from `go-pathrs`.
- Bridges high-level Go callers to low-level fd-based procfs operations, including thread-sensitive `/proc/thread-self` access safety.

**Risks / edge cases**
- `ProcPid` panics instead of returning error on invalid pid input.
- PID recycling caveat explicitly documented; `OpenPid` can be unsafe if lifecycle assumptions fail.
- `OpenThreadSelf` requires strict caller discipline to always call `ThreadCloser`; leaks thread lock otherwise.
- `OpenRoot/OpenSelf/OpenPid` panic if internal logic unexpectedly returns non-nil closer (defensive invariant checks).
- `Close()` on cached/default handle may be a no-op; lifecycle semantics depend on `libpathrs` behavior.

**Study notes**
- Core safety pattern: fd-relative procfs operations + controlled base selection.
- Important distinction: `OpenSelf` is generally preferred; `OpenThreadSelf` only when per-thread kernel state matters.
- `open()` centralizes the lock/unlock error-path cleanup logic (deferred unlock on failure).
- TODOs in file indicate potential future API/implementation changes:
  - Better fd helper abstraction (`fdutils.WithFileFd`-like)
  - Possibly expose internal `open`
  - Verify `<0` fd special-case expectation against `PATHRS_PROC_DEFAULT_ROOTFD`.


# Research: sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-028634-5ae42097096b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

**Purpose**
- Linux-only safe `/proc` access wrapper for `go-pathrs`.
- Exposes a higher-level Go API (`Handle`, `Open*`, `Readlink`) over lower-level `libpathrs` procfs primitives, including thread-aware behavior for `/proc/thread-self`.

**Important Symbols / Configuration**
- `ProcBase` + constants:
  - `ProcRoot`, `ProcSelf`, `ProcThreadSelf` select resolution base.
  - `ProcPid(pid)` builds `/proc/$pid` base with range check (`0 <= pid < 2^31`), panics on invalid input.
- `Handle`:
  - Wraps an internal `*os.File` proc handle.
  - `fd()` falls back to `libpathrs.ProcDefaultRootFd` when no file is present.
- Open options:
  - `OpenOption` mutates `libpathrs.ProcfsOpenHow`.
  - `UnmaskedProcRoot` sets `ProcfsNewUnmasked`.
  - `Open(opts...)` calls `libpathrs.ProcfsOpen`.
- Access methods:
  - `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`.
  - Shared internal `open(base,path,flags)` applies `runtime.LockOSThread` only for `ProcThreadSelf`.
- `ThreadCloser`:
  - Callback returned by `OpenThreadSelf`; caller must invoke to unlock OS thread.
- `Readlink(base,path)` delegates to `libpathrs.ProcReadlinkat`.

**Dependencies**
- Stdlib: `os`, `runtime`.
- Internal modules:
  - `cyphar.com/go-pathrs/internal/libpathrs` (syscall-safe procfs backend, flags/types).
  - `cyphar.com/go-pathrs/internal/fdutils` (`MkFile` from raw fd).

**Integration Role**
- Vendor layer used by container/runtime code to safely read/open procfs entries without ad-hoc path traversal logic.
- Centralizes base selection (`/proc`, `/proc/self`, `/proc/thread-self`, `/proc/$pid`) and thread-pinning semantics so callers avoid subtle Go scheduler/thread issues.

**Risks / Edge Cases**
- `ProcPid` panics instead of returning error for invalid pid input.
- `OpenThreadSelf` requires strict caller discipline: forgetting `ThreadCloser` can strand goroutine on locked OS thread.
- PID recycling risk explicitly acknowledged for `ProcPid`/`OpenPid`; unsafe outside constrained cases.
- Comments mark TODOs:
  - Better fd abstraction (`fdutils.WithFileFd`-like).
  - Clarify `<0` fd behavior against default root fd constant.
  - Possible exposure/shape changes of internal `open`.

**Study Notes**
- This file is policy/API glue; correctness-critical behavior mostly lives in `libpathrs` (proc open/readlink implementations and masking semantics).
- Key design choice: thread locking is deferred to only `ProcThreadSelf`, while `Readlink` path avoids requiring manual thread pinning for that case.



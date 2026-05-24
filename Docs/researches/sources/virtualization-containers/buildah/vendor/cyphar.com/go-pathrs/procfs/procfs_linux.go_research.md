# Research: sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-027613-091faa51d4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

**Purpose**
- Linux-only wrapper around `libpathrs` for safe `/proc` access.
- Exposes a Go-friendly API (`Handle`, `Open*`, `Readlink`) that avoids unsafe direct path traversal and handles thread-specific `/proc` semantics.

**Important symbols / configuration**
- `ProcBase` + constants:
  - `ProcRoot` (`/proc`)
  - `ProcSelf` (`/proc/self`)
  - `ProcThreadSelf` (`/proc/thread-self`)
- `ProcPid(pid int) ProcBase`:
  - Validates PID range (`0 <= pid < 2^31`) and panics on invalid input.
  - Explicitly warns about PID recycling safety.
- `Handle`:
  - Wraps optional `*os.File` proc handle (`inner`), with fallback to `libpathrs.ProcDefaultRootFd`.
- `OpenOption` + `UnmaskedProcRoot`:
  - Option mutates `libpathrs.ProcfsOpenHow`; `UnmaskedProcRoot` sets `ProcfsNewUnmasked`.
- `Open(opts...)`:
  - Builds open config, calls `libpathrs.ProcfsOpen`, converts fd to `*os.File` when non-negative.
- `open(base, path, flags)` (internal):
  - Core operation for all `Open*` methods.
  - For `ProcThreadSelf`, calls `runtime.LockOSThread` and returns `ThreadCloser` (`runtime.UnlockOSThread`).
- Public open methods:
  - `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`.
- `Readlink(base, path)`:
  - Safe symlink target read through `libpathrs.ProcReadlinkat`.

**Dependencies**
- `cyphar.com/go-pathrs/internal/libpathrs`:
  - All core procfs syscalls/open semantics and constants.
- `cyphar.com/go-pathrs/internal/fdutils`:
  - FD→`*os.File` conversion (`MkFile`).
- Go stdlib:
  - `os` for file wrapping/close.
  - `runtime` for OS-thread pinning around `/proc/thread-self`.

**Integration role in Buildah vendor tree**
- Provides hardened procfs access primitive likely used by higher-level path-resolution and container/runtime code.
- Encapsulates tricky Linux `/proc` behaviors (masking, thread identity, PID race concerns) so callers can use stable `Open*`/`Readlink` APIs.

**Risks / edge cases**
- `OpenThreadSelf` requires caller to always execute returned `ThreadCloser`; leaking it can pin goroutines to threads and create scheduler/resource issues.
- `ProcPid` uses `panic` for invalid PID input (library consumer footgun vs. error-return style).
- PID recycling hazards remain for `OpenPid`/`ProcPid`; API documents but cannot fully prevent misuse.
- `Close()` is effectively no-op for default cached handle (`inner == nil`), which may surprise callers expecting deterministic FD teardown.
- Internal invariants panic if non-nil closer appears for non-thread bases (“should not happen”)—good assertion, but panic path exists if invariant breaks.

**Study notes**
- The file is mostly policy/ergonomics; syscall safety logic is delegated to `libpathrs`.
- Design pattern: thin wrapper with explicit lifecycle contract (`os.File.Close` vs separate `ThreadCloser`).
- Comments strongly encode operational guidance; correctness depends on callers following documented thread/PID rules.


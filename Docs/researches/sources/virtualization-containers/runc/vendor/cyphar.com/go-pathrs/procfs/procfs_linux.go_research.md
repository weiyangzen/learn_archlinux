# Research: sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-037072-7979bb648d70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

### Purpose
Linux-only `procfs` wrapper that exposes safer `/proc` access for callers, delegating low-level safety mechanics to `libpathrs`. It provides structured APIs for opening paths under `/proc`, `/proc/self`, `/proc/thread-self`, and `/proc/$pid`, plus safe `readlink`.

### Important Symbols / Configuration
- `ProcBase` + constants:
  - `ProcRoot`, `ProcSelf`, `ProcThreadSelf` map to libpathrs base selectors.
- `ProcPid(pid int) ProcBase`:
  - Validates PID range (`0 <= pid < 2^31`), panics on invalid values.
- `Handle`:
  - Holds optional `*os.File` (`inner`) representing proc root handle.
  - `fd()` falls back to `libpathrs.ProcDefaultRootFd` if no explicit file.
- Open options:
  - `type OpenOption func(*libpathrs.ProcfsOpenHow) error`
  - `UnmaskedProcRoot` sets `ProcfsNewUnmasked`.
- Openers:
  - `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`.
  - Shared internal path: `open(base, path, flags)`.
- Thread lifecycle:
  - `ThreadCloser func()`: required unlock callback for `OpenThreadSelf`.

### Dependencies
- Stdlib: `os`, `runtime`.
- Internal packages:
  - `cyphar.com/go-pathrs/internal/libpathrs` (core procfs syscalls / policies).
  - `cyphar.com/go-pathrs/internal/fdutils` (`MkFile` from returned fd).

### Integration Role
Vendor layer used by `runc` via `go-pathrs` to interact with procfs without ad-hoc path handling. It centralizes:
- base selection (`self`/`thread-self`/`pid`),
- fd-based open/readlink operations,
- Go runtime thread pinning requirements for thread-local proc paths.

### Risks / Edge Cases
- `ProcPid` panics instead of returning error (caller misuse can crash).
- `OpenThreadSelf` requires caller to always invoke `ThreadCloser`; forgetting leaks thread pinning (`LockOSThread` imbalance).
- PID reuse hazards explicitly documented for `ProcPid`/`OpenPid`.
- `OpenRoot`/`OpenSelf`/`OpenPid` panic if a non-nil closer is unexpectedly returned (defensive invariant checks).
- `Handle.Close()` is effectively a no-op for global/default handle mode (`inner == nil`).

### Study Notes
- Safety-critical behavior is mostly in `libpathrs` (`ProcfsOpen`, `ProcOpenat`, `ProcReadlinkat`), so this file is mainly API shaping + runtime/thread correctness.
- Key mental model: `OpenThreadSelf` is a two-resource operation (`os.File.Close` and `ThreadCloser`), not one.
- TODOs indicate possible future API/implementation shifts (`fdutils.WithFileFd` style, default-fd validation, exposing lower-level open).


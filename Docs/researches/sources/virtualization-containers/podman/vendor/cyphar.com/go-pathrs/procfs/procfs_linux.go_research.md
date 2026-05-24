# Research: sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go

Source group: `group-035108-ce081ce8df9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/procfs/procfs_linux.go`

- **Purpose**: Linux-only safe `/proc` access layer for `go-pathrs`, wrapping low-level `libpathrs` calls with Go-friendly types (`Handle`, `ProcBase`) and thread-safety behavior for `/proc/thread-self`.
- **Important symbols/configuration**:
  - `//go:build linux`: file is only compiled on Linux.
  - `ProcBase` + constants `ProcRoot`, `ProcSelf`, `ProcThreadSelf`: select procfs base path.
  - `ProcPid(pid int)`: builds `/proc/$pid` base; validates range and panics on invalid values.
  - `Handle` (`inner *os.File`): procfs root handle wrapper; `fd()` falls back to `libpathrs.ProcDefaultRootFd` when `inner == nil`.
  - `OpenOption` and `UnmaskedProcRoot`: option system for `Open`; `UnmaskedProcRoot` sets `ProcfsNewUnmasked`.
  - `Open(opts...)`: constructs `libpathrs.ProcfsOpenHow`, calls `libpathrs.ProcfsOpen`, wraps returned fd in `os.File`.
  - `open(...)`: internal core opener; uses `runtime.LockOSThread` when base is `ProcThreadSelf`, returning `ThreadCloser`.
  - Public openers: `OpenRoot`, `OpenSelf`, `OpenPid`, `OpenThreadSelf`.
  - `Readlink(base, path)`: safe symlink read via `libpathrs.ProcReadlinkat`.
- **Dependencies**:
  - Stdlib: `os`, `runtime`.
  - Internal: `cyphar.com/go-pathrs/internal/libpathrs`, `.../fdutils`.
  - Relies on `libpathrs` for actual secure procfs fd/path operations and policy flags.
- **Integration role**:
  - Acts as the high-level procfs API boundary for callers in vendored `go-pathrs`.
  - Encapsulates tricky Linux procfs semantics (masked/unmasked roots, thread-vs-process proc views, fd defaults) so higher layers can request proc files safely.
- **Risks / sharp edges**:
  - `ProcPid` panics on invalid pid instead of returning error.
  - `open` may lock OS thread for `ProcThreadSelf`; caller must always run returned `ThreadCloser`, independent of `File.Close`, or risk thread pinning/leak-like behavior.
  - PID recycling caveat remains for `OpenPid`/`ProcPid`; documented but not enforced.
  - Several “should not happen” `panic` checks if unexpected `closer` appears for non-thread bases.
- **Study notes**:
  - Prefer `OpenSelf` for normal Go workloads; use `OpenThreadSelf` only when thread-local kernel state matters.
  - Treat `ThreadCloser` as mandatory cleanup primitive, similar importance to closing file descriptors.
  - Review `libpathrs` constants (`ProcDefaultRootFd`, `ProcfsNewUnmasked`) to understand fallback/global-handle behavior and masking model.


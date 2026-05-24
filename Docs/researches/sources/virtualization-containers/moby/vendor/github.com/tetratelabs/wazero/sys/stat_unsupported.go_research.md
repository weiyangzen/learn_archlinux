# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat_unsupported.go

Source group: `group-034027-327fa1f90855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/clock.go`
- **Purpose**: Defines clock/scheduling function types used by wazero’s `sys` layer, abstracting host time and yielding behavior.
- **Important symbols/config**:
  - `ClockResolution uint32`: nanosecond granularity metadata.
  - `Walltime func() (sec int64, nsec int32)`: epoch wall clock.
  - `Nanotime func() int64`: monotonic-like elapsed-time source.
  - `Nanosleep func(ns int64)`, `Osyield func()`: sleep/yield hooks.
- **Dependencies**: No imports; pure type contracts.
- **Integration role**: Enables host/runtime injection of clock behavior without hard-coding OS APIs into higher layers.
- **Risks**:
  - `ClockResolution` capped at `uint32`; very large nanos values cannot be represented.
  - `Nanotime` only requires monotonic increment, not epoch or non-negative values.
  - Documented platform precision limits (e.g., Windows) can affect timeout/scheduling accuracy.
- **Study notes**: This file is interface-level plumbing; real behavior is defined by whichever component wires these function values.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/error.go`
- **Purpose**: Defines standardized module-exit error semantics for function calls and context-driven termination.
- **Important symbols/config**:
  - Reserved exit codes: `ExitCodeContextCanceled = 0xffffffff`, `ExitCodeDeadlineExceeded = 0xefffffff`.
  - `ExitError{ exitCode uint32 }`, `NewExitError`, `ExitCode()`, `Error()`, `Is(error)`.
  - Singleton `exitZero` avoids allocating success-code errors repeatedly.
- **Dependencies**: `context` (mapping cancellation/timeouts), `fmt` (error strings).
- **Integration role**: Bridges Wasm-style exit codes and Go error handling (`errors.Is` compatibility with `context.Canceled`/`DeadlineExceeded`).
- **Risks**:
  - Reserved-code assumption can conflict if a guest program intentionally emits those values.
  - Pointer-type matching in `Is` requires `*ExitError` target.
- **Study notes**: Important compatibility layer for callers that treat Wasm exits, host aborts, and context cancellation uniformly.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat.go`
- **Purpose**: Defines cross-platform file-stat representation (`Stat_t`) and fallback conversion from `fs.FileInfo`.
- **Important symbols/config**:
  - Type aliases: `Inode = uint64`, `EpochNanos = int64`.
  - `Stat_t` fields: `Dev`, `Ino`, `Mode`, `Nlink`, `Size`, `Atim`, `Mtim`, `Ctim`.
  - `NewStat_t(info fs.FileInfo)` returns existing `*Stat_t` from `info.Sys()` when present; otherwise delegates to `statFromFileInfo`.
  - `defaultStatFromFileInfo` sets conservative defaults (`Ino/Dev=0`, `Nlink=1`, all times from `ModTime`).
- **Dependencies**: `io/fs`.
- **Integration role**: Core ABI-facing metadata shape for WASI/POSIX emulation, hiding OS-specific `syscall.Stat_t` differences.
- **Risks**:
  - Fallback path can lose fidelity (inode/device/link count/access/change times).
  - `Ino=0` can affect file-equivalence behavior in downstream consumers.
- **Study notes**: This is the canonical schema; OS files implement `statFromFileInfo` to populate it accurately.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat_bsd.go`
- **Purpose**: BSD-family implementation of `statFromFileInfo`.
- **Important symbols/config**:
  - Build tag: `darwin || freebsd || netbsd`.
  - `sysParseable = true`.
  - Parses `info.Sys().(*syscall.Stat_t)` and maps `Dev/Ino/Nlink/Size` plus `Atimespec/Mtimespec/Ctimespec` to epoch nanos.
- **Dependencies**: `io/fs`, `syscall`.
- **Integration role**: Provides high-fidelity stat extraction on BSD-like platforms.
- **Risks**:
  - If `info.Sys()` is not `*syscall.Stat_t`, silently falls back to low-fidelity defaults.
  - Time conversion assumes expected struct fields exist per targeted BSD variants.
- **Study notes**: Mirrors POSIX path but with BSD-specific `*timespec` field names.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat_posix.go`
- **Purpose**: Linux/OpenBSD/DragonFly/Solaris implementation of `statFromFileInfo`.
- **Important symbols/config**:
  - Build tag: `linux || openbsd || dragonfly || solaris`.
  - `sysParseable = true`.
  - Parses `*syscall.Stat_t`; uses `Atim/Mtim/Ctim` fields for nanosecond timestamps.
- **Dependencies**: `io/fs`, `syscall`.
- **Integration role**: Main POSIX extraction path for common server targets (notably Linux).
- **Risks**:
  - Type assertion failure on `info.Sys()` triggers reduced-accuracy fallback.
  - Platform-specific syscall struct differences are handled by build tags, but future OS/API shifts could break assumptions.
- **Study notes**: Very similar to BSD file; key distinction is timestamp field naming/shape.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat_unsupported.go`
- **Purpose**: Fallback implementation for unsupported OS targets.
- **Important symbols/config**:
  - Build tag excludes known supported platforms (including Windows).
  - `sysParseable = false`.
  - `statFromFileInfo` always returns `defaultStatFromFileInfo(info)`.
- **Dependencies**: `io/fs`.
- **Integration role**: Keeps package buildable on other targets while explicitly signaling lack of parseable `info.Sys()` support.
- **Risks**:
  - Always low-fidelity stat metadata.
  - Comment notes exclusion of 32-bit in this support model; portability gaps may remain.
- **Study notes**: This file defines the “minimum viable” behavior contract for unknown platforms.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/sys/stat_windows.go`
- **Purpose**: Windows-specific `statFromFileInfo` implementation.
- **Important symbols/config**:
  - No explicit build tag in snippet (Go file naming enforces `_windows.go` target).
  - `sysParseable = true`.
  - Parses `*syscall.Win32FileAttributeData`; fills times from `LastAccessTime`, `LastWriteTime`, `CreationTime`.
  - Sets unavailable fields to fixed defaults (`Ino=0`, `Dev=0`, `Nlink=1`).
- **Dependencies**: `io/fs`, `syscall`.
- **Integration role**: Adapts Windows file metadata into shared `Stat_t` despite missing inode/device/link details in used struct.
- **Risks**:
  - Structural metadata fidelity is lower than POSIX/BSD paths.
  - Type assertion miss falls back to generic defaults.
- **Study notes**: Windows support is intentionally partial for fields absent from `Win32FileAttributeData`; time fields remain precise.


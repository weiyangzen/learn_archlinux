# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/host/host_nocgo.go

Source group: `group-035175-27bfe2aecc6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/host/host.go`
- **Purpose**: Provides `BootTime()` for Linux by reading host boot timestamp (`btime`) from `/proc/stat`, returning Unix seconds.
- **Important symbols/config**:
  - `BootTime() (int64, error)`
  - shared package cache pointer `bootTime` (declared in cgo/nocgo files)
- **Dependencies**: `os`, `bufio.Scanner`, `strings.Fields`, `strconv.ParseInt`; hard dependency on procfs (`/proc/stat`).
- **Integration role**: Supplies a cached boot-time primitive used by higher-level psgo process-time calculations (e.g., converting process start/jiffies to wall-clock).
- **Risks / edge cases**:
  - Comment says `/proc/uptime`, implementation uses `/proc/stat` (doc drift).
  - File handle is opened but never explicitly closed.
  - `scanner.Err()` is never checked; read errors could be missed.
  - Global cache is unsynchronized (possible data race under concurrent first access).
- **Study notes**: In Linux tooling, `btime` from `/proc/stat` is common for epoch-based boot time; compare with `/proc/uptime`-based derivation.

### `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/host/host_cgo.go`
- **Purpose**: cgo-backed implementation of `ClockTicks()` using libc `sysconf(_SC_CLK_TCK)`.
- **Important symbols/config**:
  - cgo import block with `<unistd.h>`
  - cached globals: `clockTicks`, `bootTime`
  - `ClockTicks() (int64, error)`
- **Dependencies**: cgo toolchain + libc; build selected when cgo is enabled.
- **Integration role**: Provides host clock tick rate (`HZ`) needed by psgo for translating kernel tick-based counters.
- **Risks / edge cases**:
  - No explicit error handling for `sysconf` returning `-1`; function still returns nil error.
  - Same unsynchronized global cache pattern (racy initialization).
- **Study notes**: This path is simpler and likely more robust than parsing auxv, but introduces cgo/runtime/libc dependency.

### `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/host/host_nocgo.go`
- **Purpose**: non-cgo fallback for `ClockTicks()` by reading `AT_CLKTCK` from `/proc/self/auxv`.
- **Important symbols/config**:
  - Build tag: `//go:build !cgo`
  - `getNativeEndianness()`
  - `getFromAuxv(what uint, whatName string) (uint, error)`
  - constant `atClktck = 17`
  - cached globals: `clockTicks`, `bootTime`
- **Dependencies**: `os.ReadFile`, `encoding/binary`, `unsafe`; Linux auxv format and procfs (`/proc/self/auxv`).
- **Integration role**: Ensures `ClockTicks()` works in pure-Go builds where cgo is disabled.
- **Risks / edge cases**:
  - Uses `unsafe` and machine word-size assumptions (`int` size 4/8 only).
  - Loop assumes auxv buffer is well-formed; no explicit bounds validation per record.
  - If `AT_CLKTCK` absent/unreadable (restricted procfs), returns error and may break callers.
  - Unsynchronized cache initialization race mirrors other files.
- **Study notes**: Good example of cgo parity via ELF auxiliary vector; useful to compare with `getauxval` semantics and container/procfs permission constraints.


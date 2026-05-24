# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/internal/common/readlink_linux.go

Source group: `group-035473-652b3bab5761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `common.go`
- **Purpose:** Core cross-platform utility layer for internal gopsutil operations: command execution, file parsing helpers, env/path indirection, string/number conversion, timing, and generic helpers.
- **Important symbols/config:** `Invoker` + `Invoke`/`FakeInvoke`; global `Timeout` (3s); host path resolvers (`HostProc`, `HostSys`, etc.) via env vars (`HOST_PROC`, `HOST_ROOT`, ...); `ErrNotImplementedError`, `ErrTimeout`.
- **Dependencies:** stdlib-heavy (`os`, `exec`, `bufio`, `context`, `filepath`, `reflect`, `slices`, `time`, etc.) plus `github.com/shirou/gopsutil/v4/common` for contextual env override (`common.EnvKey` / `EnvMap`).
- **Integration role:** Shared foundation used by platform-specific collectors to avoid duplicated parsing and path logic; `FakeInvoke` enables deterministic test fixtures under `testdata/<GOOS>/...`.
- **Risks:** multiple `mustParse*` helpers intentionally ignore parse errors (silent zero values); `ReadInts` expects newline-terminated single-line files; `PathExistsWithContents` assumes “>4 bytes” as meaningful; command output merges stdout/stderr, which can blur error parsing.
- **Study notes:** Host path indirection is central for container/chroot-aware metrics. `GetEnvWithContext` enables per-request filesystem roots without global env mutation.

## `common_aix.go`
- **Purpose:** AIX boot-time/uptime support using `ps` output rather than Linux-style `/proc` semantics.
- **Important symbols/config:** `UptimeWithContext`, `BootTimeWithContext`, `ParseUptime`; expected `ps -o etimes -p 1` formats (`D-HH:MM:SS`, `HH:MM:SS`, `MM:SS`).
- **Dependencies:** `Invoker` command execution abstraction from `common.go`; `strconv`, `strings`, `context`.
- **Integration role:** Supplies AIX implementation for common uptime/boottime APIs, feeding higher-level host metrics.
- **Risks:** parser returns `0` on malformed segments with no detailed error from `ParseUptime`; assumes second line of `ps` exists and is stable format.
- **Study notes:** Boot time is computed as `TimeSince(uptimeSeconds)`, so wall-clock correctness depends on system time integrity.

## `common_darwin.go`
- **Purpose:** Darwin/macOS native interop layer via dynamic symbol loading (`purego`) for IOKit, CoreFoundation, and libSystem APIs.
- **Important symbols/config:** `library` cache with thread-safe `getFunc`; wrapper types `CoreFoundationLib`, `IOKitLib`, `SystemLib`; many function typedefs/constants; `SMC` abstraction (`NewSMC`, `CallStruct`, `Close`); C-string helpers (`CStr`, `GoString`).
- **Dependencies:** `github.com/ebitengine/purego`, `unsafe`, `sync`, `math`, stdlib errors/fmt.
- **Integration role:** Enables hardware/process/system data retrieval without cgo; used by macOS-specific sensors/process collectors.
- **Risks:** heavy `unsafe` and FFI boundary risk (signature mismatch, lifetime issues, resource leaks if `CFRelease`/`Close` missed); runtime symbol resolution failures surface late; concurrency correctness depends on `fnMap` lock discipline.
- **Study notes:** `getFunc` double-checked locking avoids repeated symbol registration overhead. `GetCFStringBufLengthForUTF8` mirrors Apple logic for safe buffer sizing.

## `common_freebsd.go`
- **Purpose:** FreeBSD/OpenBSD low-level sysctl helpers for typed and raw kernel queries.
- **Important symbols/config:** `SysctlUint` (4/8-byte decode), `CallSyscall` (two-phase `SYS___SYSCTL`: size probe then data fetch).
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`, `fmt`.
- **Integration role:** Backend utility for BSD collectors requiring binary sysctl payloads and variable-length buffers.
- **Risks:** direct `unsafe` casts depend on expected kernel buffer layout; unexpected sizes return errors; assumes non-empty `mib`.
- **Study notes:** pattern mirrors common BSD syscall idiom and is reused in other BSD-targeted files.

## `common_linux.go`
- **Purpose:** Linux-specific host/process count, boot time, virtualization detection, and `/etc/os-release` parsing.
- **Important symbols/config:** `cachedBootTime` (atomic); virtualization cache (`cachedVirtMap` + mutex + `sync.Once`); `BootTimeWithContext(enableCache)`, `VirtualizationWithContext`, `GetOSReleaseWithContext`.
- **Dependencies:** `os`, `syscall`, `sync/atomic`, `time`, path helpers from `common.go`.
- **Integration role:** Core Linux heuristics feeding host metadata and environment detection used broadly in gopsutil.
- **Risks:** virtualization detection is heuristic and order-dependent (later checks overwrite earlier system/role); one-time cache can lock in stale/partial result; permission fallback (`syscall.Sysinfo`) changes code path and precision.
- **Study notes:** Container awareness is implemented through host path indirection and marker-file/cgroup checks (`.dockerenv`, `self/cgroup`, `1/environ`, etc.).

## `common_netbsd.go`
- **Purpose:** NetBSD raw sysctl syscall helper.
- **Important symbols/config:** `CallSyscall` identical two-pass length/data pattern.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Shared primitive for NetBSD-specific collectors needing kernel structs via MIB.
- **Risks:** same unsafe and MIB-validity assumptions as other BSD variants.
- **Study notes:** intentionally minimal portability shim.

## `common_openbsd.go`
- **Purpose:** OpenBSD raw sysctl syscall helper.
- **Important symbols/config:** `CallSyscall` two-pass `SYS___SYSCTL` implementation.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** OpenBSD kernel data access primitive.
- **Risks:** same as NetBSD/FreeBSD syscall wrappers.
- **Study notes:** near-duplicate of NetBSD file; likely maintained separately for build-tag clarity.

## `common_unix.go`
- **Purpose:** Unix-family helper for invoking `lsof` and normalizing results.
- **Important symbols/config:** `CallLsofWithContext`; argument templates differ for `pid==0` vs scoped PID; special handling of `exec.ErrNotFound` and `exit status 1` with empty output.
- **Dependencies:** `context`, `os/exec`, `strconv`, `strings`; `Invoker`.
- **Integration role:** Reusable process/file-descriptor discovery mechanism for Linux/FreeBSD/Darwin/OpenBSD collectors.
- **Risks:** parses human-readable `lsof` output (format drift risk); non-empty stderr with exit 1 can still propagate unclear errors.
- **Study notes:** skips header row and blank lines, returning raw data lines for caller-side parsing.

## `common_windows.go`
- **Purpose:** Windows interop/utilities for PDH counters, WMI querying with timeout protection, DOS path conversion, NT status handling, and dynamic syscall wrappers.
- **Important symbols/config:** lazy DLL/proc bindings (`kernel32`, `ntdll`, `pdh`, `psapi`, `powrprof`); PDH structs/constants; `Win32PerformanceCounter`; `WMIQueryWithContext`; `CallWithExpandingBuffer`; `NtQuerySystemInformation`.
- **Dependencies:** `golang.org/x/sys/windows`, `github.com/yusufpapurcu/wmi`, `syscall`, `unsafe`, `reflect`, stdlib.
- **Integration role:** Base layer for many Windows metrics collectors (CPU queue, handles, process/system metadata).
- **Risks:** unsafe pointer/slice-header manipulation in buffer growth; potential goroutine leak risk is mitigated by buffered channel but WMI call itself may still run past timeout; API return-code handling must be exact.
- **Study notes:** `ConvertDOSPath` resolves native device paths by probing `A:`..`Z:` with `QueryDosDeviceW`, useful for reconciling kernel and user-visible paths.

## `endian.go`
- **Purpose:** Runtime endianness check utility.
- **Important symbols/config:** `IsLittleEndian()` using `unsafe` inspection of `int16`.
- **Dependencies:** `unsafe`.
- **Integration role:** Small shared primitive for binary decoding paths that need endianness awareness.
- **Risks:** minimal; relies on standard memory layout assumptions valid in Go-supported architectures.
- **Study notes:** deterministic and allocation-free.

## `readlink_linux.go`
- **Purpose:** Linux-optimized `Readlink` equivalent with pooled buffer reuse.
- **Important symbols/config:** `bufferPool` sized by `syscall.PathMax`; `ignoringEINTR2`; `fixCount`; `Readlink(name)`.
- **Dependencies:** `syscall`, `sync`, `os`, `errors`.
- **Integration role:** Reduces allocations in high-frequency symlink reads (common in `/proc` traversal).
- **Risks:** fixed `PathMax` buffer may truncate if kernel behavior/path assumptions diverge; pooling correctness depends on not retaining returned buffer (safe here since converted to string before put).
- **Study notes:** mirrors stdlib internal retry/count-fix patterns for syscall robustness.

## `sleep.go`
- **Purpose:** Context-aware sleep primitive.
- **Important symbols/config:** `Sleep(ctx, interval)` with timer stop/drain on cancel.
- **Dependencies:** `context`, `time`.
- **Integration role:** Common cancellation-friendly wait utility for polling/retry paths.
- **Risks:** low; explicit drain avoids timer channel leaks/races.
- **Study notes:** preferable to `time.Sleep` where cancellation is required.

## `warnings.go`
- **Purpose:** Aggregates multiple non-fatal errors into a bounded warning container implementing `error`.
- **Important symbols/config:** `Warnings` struct (`List`, `tooManyErrors`, `Verbose`); cap `maxWarnings=100`; messages for truncation/count.
- **Dependencies:** `fmt`, `strings`.
- **Integration role:** Lets collectors return partial-success diagnostics without failing hard.
- **Risks:** after cap reached, detailed later errors are dropped; non-verbose mode loses per-error detail.
- **Study notes:** `Reference()` returns `nil` when empty, enabling idiomatic optional warning returns.


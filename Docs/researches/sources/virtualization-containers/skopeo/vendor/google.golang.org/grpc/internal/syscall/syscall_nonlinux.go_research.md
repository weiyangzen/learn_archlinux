# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/syscall/syscall_nonlinux.go

Source group: `group-037731-83046fd98256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/syscall/syscall_linux.go`

**Purpose**
- Linux-specific low-level helpers for gRPC internals: process CPU accounting (`clock_gettime`, `getrusage`) and TCP socket user-timeout accessors.

**Important symbols / configuration**
- `GetCPUTime() int64`: reads `CLOCK_PROCESS_CPUTIME_ID` via `unix.ClockGettime`; returns nanoseconds (`Timespec.Nano()`).
- `type Rusage = syscall.Rusage`: Linux alias to native resource-usage struct.
- `GetRusage() *Rusage`: wraps `syscall.Getrusage(RUSAGE_SELF, ...)`.
- `CPUTimeDiff(first, latest *Rusage) (float64, float64)`: computes elapsed user/system CPU time in seconds from `Sec` + `Usec`.
- `SetTCPUserTimeout(conn net.Conn, timeout time.Duration) error`: sets `TCP_USER_TIMEOUT` in milliseconds for `*net.TCPConn`.
- `GetTCPUserTimeout(conn net.Conn) (int, error)`: reads `TCP_USER_TIMEOUT`; returns error for non-`*net.TCPConn`.

**Dependencies**
- Stdlib: `net`, `syscall`, `time`, `fmt`.
- External: `golang.org/x/sys/unix` (clock + TCP constant), `google.golang.org/grpc/grpclog`.
- Socket control path uses `(*net.TCPConn).SyscallConn().Control(...)`.

**Integration role**
- Acts as OS-adapter layer for gRPC core internals on Linux.
- Supports observability/telemetry-like CPU tracking and transport tuning (TCP user timeout behavior).

**Risks / edge cases**
- `GetCPUTime` calls `logger.Fatal(err)` on clock failure; this is process-terminating behavior.
- `GetRusage()` ignores returned error from `syscall.Getrusage`; callers cannot detect failure.
- `SetTCPUserTimeout` silently no-ops for non-TCP `net.Conn`, which may hide misconfiguration.
- Timeout conversion truncates to whole milliseconds (`int(timeout/time.Millisecond)`), with potential overflow/invalid values on extreme durations.
- Closure captures `err` in `Control`; correctness depends on expected `RawConn.Control` callback semantics.

**Study notes**
- Compare with gRPC call sites to see how fatal/no-op/error behavior is relied on.
- Verify whether socket option availability or privilege constraints are handled upstream.
- If auditing reliability, prioritize error handling consistency between CPU and TCP helpers.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/syscall/syscall_nonlinux.go`

**Purpose**
- Non-Linux stub implementation of the same internal syscall API, preserving cross-platform buildability with safe fallbacks.

**Important symbols / configuration**
- Build constraints: `//go:build !linux` and `// +build !linux`.
- `once sync.Once` + `log()`: emits a single informational message about unsupported CPU-time info.
- Stubbed APIs:
  - `GetCPUTime() int64` → `0`
  - `type Rusage struct{}`
  - `GetRusage() *Rusage` → `nil`
  - `CPUTimeDiff(*Rusage, *Rusage)` → `0, 0`
  - `SetTCPUserTimeout(...)` → `nil`
  - `GetTCPUserTimeout(...)` → `-1, nil` (`-1` signals unsupported)

**Dependencies**
- Stdlib: `net`, `sync`, `time`.
- External: `google.golang.org/grpc/grpclog`.

**Integration role**
- Provides ABI-compatible no-op behavior where Linux syscalls/options are unavailable.
- Lets higher-level gRPC code compile/run on non-Linux without conditional logic at call sites.

**Risks / edge cases**
- Unsupported behavior is mostly silent (only one info log), so callers may treat default values as real metrics/settings.
- `GetRusage()` returns `nil` despite signature returning `*Rusage`; unsafe callers may dereference.
- `GetTCPUserTimeout` returning `-1, nil` requires caller-side sentinel handling to avoid false success.

**Study notes**
- Check upstream callers for explicit handling of `nil` rusage, zero CPU diffs, and `-1` timeout.
- For portability hardening, confirm whether unsupported cases should return typed errors instead of sentinel values.


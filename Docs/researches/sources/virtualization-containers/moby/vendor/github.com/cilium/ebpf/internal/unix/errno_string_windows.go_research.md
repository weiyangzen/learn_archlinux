# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/errno_string_windows.go

Source group: `group-033067-143942d293de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/doc.go`
- **Purpose:** Declares `internal/unix` as a portability shim that re-exports Linux-oriented `x/sys/unix` surface while keeping non-Linux builds compilable.
- **Important symbols/config:** Package contract states non-Linux stubs must return errors, use non-zero distinct errno/constants, and keep type/member names.
- **Dependencies:** Conceptually depends on `golang.org/x/sys/unix` and internal callers expecting Unix-like APIs.
- **Integration role:** Defines the design boundary for all other files in this package.
- **Risks:** Adding custom API here would fragment call sites; comment explicitly says to use `internal/sys` for custom additions.
- **Study notes:** This file is policy, not implementation; read first to interpret all platform-specific files correctly.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/errno_linux.go`
- **Purpose:** Linux build maps package errno constants to real Linux errno values.
- **Important symbols/config:** `type Errno = syscall.Errno`; constants like `E2BIG`, `EACCES`, `EOPNOTSUPP`, `EPOLLIN` aliased from `linux`.
- **Dependencies:** `syscall` and `golang.org/x/sys/unix` (aliased `linux`).
- **Integration role:** Gives Linux callers true kernel-compatible errno semantics.
- **Risks:** Any missing/incorrect alias can break error matching logic in higher layers.
- **Study notes:** Compare with Windows/other errno files to understand cross-platform normalization strategy.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/errno_other.go`
- **Purpose:** Non-Linux/non-Windows fallback errno definitions for compile-time compatibility.
- **Important symbols/config:** Build tag `!linux && !windows`; `Errno` alias to `syscall.Errno`; `iota+1` ensures distinct non-zero values.
- **Dependencies:** `syscall`.
- **Integration role:** Lets switch/error paths compile on unsupported OS while not pretending to be real Linux errno.
- **Risks:** Dummy values are intentionally meaningless; runtime behavior must not rely on numeric parity with Linux.
- **Study notes:** Includes both `ENOTSUP`/`ENOTSUPP`/`EOPNOTSUPP` to satisfy varied call-site expectations.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/errno_string_windows.go`
- **Purpose:** Generated `Errno.String()` implementation for Windows errno shim.
- **Important symbols/config:** Compile-time index checks enforce constant stability; `_Errno_map` maps numeric values to symbolic names.
- **Dependencies:** Generated from `stringer`; imports `strconv`.
- **Integration role:** Supports readable error formatting via `Error()` in `errno_windows.go`.
- **Risks:** If constants change and file isn’t regenerated, names/descriptions drift or compile checks fail.
- **Study notes:** Two large values (`536870912+`) are dummy non-Windows errno placeholders (`ENOTSUPP`, `ESTALE`).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/errno_windows.go`
- **Purpose:** Defines Windows-side `Errno` type and Unix-like errno constants plus behavior helpers.
- **Important symbols/config:** `type Errno uintptr`; constants mirror C runtime errno where possible; synthetic `ENOTSUPP/ESTALE` based on `syscall.APPLICATION_ERROR`; `go:generate stringer`.
- **Dependencies:** `errors`, `os`, `syscall`, plus generated stringer output.
- **Integration role:** Bridges Windows error handling to Go sentinel errors via `Is`, and supports `Temporary`/`Timeout` semantics expected by callers.
- **Risks:** Numeric mismatch vs Linux is expected; incorrect `Is` mapping could cause wrong retries/permission handling.
- **Study notes:** This file is compatibility logic, not strict POSIX fidelity.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/error.go`
- **Purpose:** Central helper for unsupported-OS stub errors with caller context.
- **Important symbols/config:** `errNonLinux()` inspects `runtime.Caller(1)`, shortens function name, wraps `internal.ErrNotSupportedOnOS`.
- **Dependencies:** `fmt`, `runtime`, `strings`, `github.com/cilium/ebpf/internal`.
- **Integration role:** Used by non-Linux stubs to produce consistent, diagnosable errors.
- **Risks:** Caller-depth assumption (`Caller(1)`) can misreport function name if wrapped further.
- **Study notes:** Error string format is `unix: <func>: <wrapped error>`, useful for troubleshooting call paths.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/strings_other.go`
- **Purpose:** Non-Linux/non-Windows string conversion stubs.
- **Important symbols/config:** Build tag `!linux && !windows`; `BytePtrFromString` returns `errNonLinux`; `ByteSliceToString` returns empty string.
- **Dependencies:** Internal `errNonLinux`.
- **Integration role:** Keeps API surface present for unsupported platforms.
- **Risks:** Silent empty string from `ByteSliceToString` can mask misuse if caller ignores platform constraints.
- **Study notes:** Behavior favors compile compatibility over functional correctness on unsupported OS.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/strings_windows.go`
- **Purpose:** Windows implementation of byte/string helpers matching package API.
- **Important symbols/config:** Delegates to `windows.BytePtrFromString`/`ByteSliceToString`; remaps `syscall.EINVAL` to package `EINVAL`.
- **Dependencies:** `syscall`, `golang.org/x/sys/windows`.
- **Integration role:** Ensures callers get package-consistent errno values even when underlying call comes from Windows API.
- **Risks:** Error normalization only handles `EINVAL`; other raw Windows errors may propagate unchanged.
- **Study notes:** Small but important glue for cross-file errno consistency.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/types_linux.go`
- **Purpose:** Linux real implementation: re-exports constants/types and forwards syscall-like functions to `x/sys/unix`.
- **Important symbols/config:** Large constant surface for BPF, epoll, mmap, perf, signals, fs magic, socket opts; type aliases (`PerfEventAttr`, `CPUSet`, etc.); wrappers (`PerfEventOpen`, `SchedSetaffinity`, `Auxv`, etc.).
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Primary backend used by cilium/ebpf internals for kernel/BPF/perf interactions on Linux.
- **Risks:** Tight coupling to `x/sys/unix` API/ABI changes; correctness depends on upstream constant and struct fidelity.
- **Study notes:** Most functions are thin delegates; behavior questions should usually be traced to `x/sys/unix` docs/source.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/unix/types_other.go`
- **Purpose:** Non-Linux compatibility layer with dummy constants, placeholder structs, and failing stubs.
- **Important symbols/config:** Build tag `!linux`; constants via `iota` (distinct only), skeletal Linux-like structs (`Statfs_t`, `PerfEventAttr`, etc.), methods returning `errNonLinux`, sentinel returns (`-1`, empty slices).
- **Dependencies:** `syscall` plus local `errNonLinux`.
- **Integration role:** Preserves compile-time API shape for all non-Linux builds (including Windows unless overridden by narrower files like `errno_windows.go`/`strings_windows.go`).
- **Risks:** Struct layout may diverge from real Linux ABI by design; any runtime use beyond guarded paths is effectively unsupported.
- **Study notes:** Key to portability strategy: match names/signatures, not behavior.


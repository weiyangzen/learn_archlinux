# Research: sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/zsyscall_windows.go

Source group: `group-035312-ab4d5e7b861b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/hvsock.go`
- **Purpose**: Cross-platform core API/types for Hyper-V sockets (`GUID`, `Addr`, `Conn`) plus shared constants and helpers.
- **Important symbols/config**:
  - `GUID` as 16-byte address/port primitive.
  - Predefined GUIDs: `GUIDZero`, `GUIDWildcard`, `GUIDBroadcast`, `GUIDChildren`, `GUIDLoopback`, `GUIDParent`.
  - `guidTemplate` used to map Linux Hyper-V service GUIDs to vsock-style ports.
  - `maxMsgSize = 8 * 1024` workaround for legacy Linux 4.9 behavior.
  - `(*GUID).Port()` validates template and extracts low 32-bit little-endian port.
- **Dependencies**: `encoding/binary`, `fmt`, `net`, `reflect`.
- **Integration role**: Foundation imported by OS-specific implementations (`linux`, `windows`, fallback) to keep address format and connection interface consistent.
- **Risks**:
  - Explicit little-endian assumption in GUID string conversion/parsing.
  - `GUIDZero` and `GUIDWildcard` are identical here; semantic distinction exists only by naming.
  - `Port()` uses `reflect.DeepEqual` on byte slices (correct but heavier than direct byte compare).
- **Study notes**: This file defines compatibility intent (Hyper-V sockets + migration path toward vsock for newer kernels).

## `sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/hvsock_fallback.go`
- **Purpose**: Non-Linux/non-Windows stub build target.
- **Important symbols/config**:
  - Build tag `// +build !linux,!windows`.
  - `Supported() == false`.
  - `Dial`/`Listen` return “not implemented on <GOOS>”.
- **Dependencies**: `fmt`, `net`, `runtime`.
- **Integration role**: Prevents unsupported platforms from silently compiling unusable behavior.
- **Risks**: No runtime capability probing beyond OS gate; always hard-disabled.
- **Study notes**: Clear portability boundary for callers: check `Supported()` before use.

## `sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/hvsock_linux.go`
- **Purpose**: Linux Hyper-V socket implementation via cgo/syscalls, including legacy-kernel compatibility behavior.
- **Important symbols/config**:
  - cgo `sockaddr_hv` mirror and wrappers (`bind_sockaddr_hv`, `connect_sockaddr_hv`, `accept_hv`, `getsockname_hv`).
  - `hvsockAF = 43`, `hvsockRaw = 1`.
  - `Supported()` probes socket creation + `getsockname` struct-size checks to distinguish legacy AF conflicts.
  - `Dial`, `Listen`, `hvsockListener`, `hvsockConn`.
  - `Write` chunks data by `maxMsgSize`; `SetDeadline`/`SetReadDeadline`/`SetWriteDeadline` are stubbed (`FIXME`, return `nil`).
  - `File()` duplicates fd with `F_DUPFD_CLOEXEC`.
- **Dependencies**: cgo C socket APIs, `syscall`, `golang.org/x/sys/unix`, `os`, `net`, `time`, `fmt`.
- **Integration role**: Linux backend for the package’s unified `Conn`/`Listener` behavior, including half-close methods.
- **Risks**:
  - Deadline methods are no-ops, so timeout semantics differ from standard `net.Conn`.
  - Error paths in `Dial`/`Listen` can leave fd cleanup responsibilities fragile if failures occur mid-flow.
  - Listener `Close()` explicitly does not unblock `Accept()` (noted in code).
  - `Write` treats partial writes as hard errors.
- **Study notes**: Linux path is intentionally conservative to support pre-merged Hyper-V socket behavior in older kernels.

## `sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/hvsock_windows.go`
- **Purpose**: Windows Hyper-V socket backend using Winsock + overlapped I/O with IO completion ports for async read/write and deadlines.
- **Important symbols/config**:
  - `init()` calls `WSAStartup(0x202)`.
  - `hvsockAF = 34`, `hvsockRaw = 1`.
  - `ErrTimeout` implements timeout semantics.
  - `hvsockConn` with close coordination (`wg`, `closing`) and per-direction `deadlineHandler`.
  - Async flow: `prepareIo` → `WSARecv`/`WSASend` → `asyncIo` completion handling.
  - Global IOCP setup: `initIo`, `ioCompletionProcessor`.
  - Same `maxMsgSize` chunked writes for compatibility.
- **Dependencies**: `syscall`, `unsafe`, `runtime`, `sync`, `sync/atomic`, `time`, `io`, plus wrappers in `zsyscall_windows.go`.
- **Integration role**: Windows production implementation; provides real deadline behavior unlike Linux stub.
- **Risks**:
  - `Read` uses `&buf[0]` without zero-length guard (potential panic on empty buffer).
  - `close()` swallows close errors; `Close()` always returns `nil`.
  - `ioCompletionProcessor` panics if completion returns `op == nil` (process-fatal behavior).
  - `timeBeginPeriod(1)` changes system timer resolution globally.
- **Study notes**: Heavily adapted from `go-winio`; complexity is mostly from robust overlapped-I/O lifecycle management.

## `sources/virtualization-containers/podman/vendor/github.com/linuxkit/virtsock/pkg/hvsock/zsyscall_windows.go`
- **Purpose**: Low-level Windows syscall shims for socket + IOCP + timing APIs.
- **Important symbols/config**:
  - Lazy DLL/proc bindings: `ws2_32.dll`, `kernel32.dll`, `winmm.dll`.
  - Wrappers: `sys_connect`, `sys_bind`, `sys_accept`, `cancelIoEx`, `createIoCompletionPort`, `getQueuedCompletionStatus`, `setFileCompletionNotificationModes`, `timeBeginPeriod`.
  - Common constants: `errnoERROR_IO_PENDING`, `socketError`, completion flags.
  - `errnoErr` boxes frequent errno values to reduce allocations.
- **Dependencies**: `syscall`, `unsafe`.
- **Integration role**: Platform syscall layer consumed by `hvsock_windows.go`; keeps Windows-specific ABI details isolated.
- **Risks**:
  - Thin wrappers depend on exact signatures/ABI; brittle if API usage contracts change.
  - Only a small set of errno values are interned/normalized.
- **Study notes**: This file is infrastructure glue; behavior correctness depends on matching Windows API expectations exactly.


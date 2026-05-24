# Research: sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/typ_cloexec_nonblock.go

Source group: `group-035320-784393ca4fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/CHANGELOG.md`
- **Purpose:** Release history and compatibility policy for vendored `mdlayher/socket`.
- **Important symbols/configuration:** Version breakpoints: `v0.4.0` (Go 1.18+), `v0.5.0` (Go 1.21+), `v0.5.1` adjusts `go.mod` back to Go 1.20 for module-upgrade behavior.
- **Dependencies:** Mentions modernization pressure from `x/sys`.
- **Integration role:** Helps Podman maintainers assess API/runtime expectations when updating this vendor package.
- **Risks:** Go-version floor changed multiple times; vendored code may diverge from upstream support assumptions.
- **Study notes:** Context-aware I/O (`ReadContext`/`WriteContext`, context-enabled send/recv/connect) and non-socket FD handling (`ENOTSOCK`) are major behavioral milestones.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/LICENSE.md`
- **Purpose:** MIT license text for the vendored package.
- **Important symbols/configuration:** Standard MIT grant + warranty disclaimer.
- **Dependencies:** None.
- **Integration role:** Defines redistribution/legal terms for Podman vendor tree.
- **Risks:** Ensure copyright/permission text remains intact in downstream redistribution.
- **Study notes:** No runtime impact; compliance artifact.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/README.md`
- **Purpose:** High-level package intent and usage boundaries.
- **Important symbols/configuration:** Not for end-user apps; intended as low-level foundation with build-tag-guarded use on UNIX-like systems.
- **Dependencies:** Go runtime netpoll integration; `syscall`/`x/sys` style low-level APIs.
- **Integration role:** Explains why higher-level packages (e.g., netlink/packet/vsock stacks) wrap this layer.
- **Risks:** Direct application use can expose unstable low-level semantics.
- **Study notes:** States support policy of “two most recent Go majors,” which is important for vendor refresh planning.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/accept.go`
- **Purpose:** Non-`accept4` platform implementation of accept wrapper.
- **Important symbols/configuration:** Build tag excludes `dragonfly/freebsd/illumos/linux`; `sysAccept = "accept"`.
- **Dependencies:** `golang.org/x/sys/unix.Accept`, `runtime.GOOS`.
- **Integration role:** Provides unified `accept` abstraction used by `Conn.Accept`.
- **Risks:** Passing nonzero flags returns an explicit error because OS lacks flagged accept path.
- **Study notes:** Protects callers from silently ignored accept flags on unsupported OSes.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/accept4.go`
- **Purpose:** `accept4`-based accept wrapper for supported OSes.
- **Important symbols/configuration:** Build tag for `dragonfly/freebsd/illumos/linux`; `sysAccept = "accept4"`.
- **Dependencies:** `unix.Accept4`.
- **Integration role:** Enables atomic `CLOEXEC/NONBLOCK` on accepted FDs via flags path.
- **Risks:** Behavior depends on OS/kernel `accept4` support quality.
- **Study notes:** Complements `accept.go` to keep `Conn.Accept` API stable across platforms.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/conn.go`
- **Purpose:** Core `Conn` type and most cross-platform socket/file-descriptor operations.
- **Important symbols/configuration:**
  - `Conn` fields: atomic `closed`, `name`, `facts`, `fd`, `rc`.
  - `facts`: `isStream`, `zeroReadIsEOF` changes read/EOF behavior.
  - `Config.NetNS`: Linux namespace selection behavior.
  - `ready(err)` retries on `EAGAIN/EINPROGRESS/EINTR`.
  - `maxRW = 1<<30` chunking for large stream reads/writes.
- **Dependencies:** `os.File` + `syscall.RawConn` + Go netpoll, `golang.org/x/sys/unix`, `context`, `sync/atomic`.
- **Integration role:** Foundation layer for vendored low-level networking in Podman-adjacent stack; wraps syscalls while preserving poller/deadline semantics.
- **Risks:**
  - Concurrency contract warning around `SyscallConn` mixed with `Conn` methods.
  - Context deadlines temporarily override set deadlines and are later disarmed.
  - `FileConn` fallback path uses `unix.Dup(fd)` after `F_DUPFD_CLOEXEC` `EINVAL`; this is worth auditing against intended source FD usage.
  - `Close` permits double-close silently (intentional), which may hide misuse patterns.
- **Study notes:** `rwT/controlT` generics centralize retry/cancel/deadline behavior; `Connect` performs `SO_ERROR` + `Getpeername` verification to avoid false-success on writable wakeups.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/conn_linux.go`
- **Purpose:** Linux-only extensions for specialized ioctl/pidfd/BPF/socket-option operations.
- **Important symbols/configuration:** `IoctlKCM*`, `Pidfd*`, `SetBPF/RemoveBPF`, packet/tpacket sockopts, `Waitid`.
- **Dependencies:** `x/sys/unix`, `x/net/bpf`, `unsafe`.
- **Integration role:** Exposes Linux-specific capabilities needed by advanced socket families and process-fd workflows.
- **Risks:**
  - `unsafe` pointer usage in `SetBPF` requires non-empty filter and correct memory layout.
  - Kernel/version capability variance for KCM/pidfd/tpacket APIs.
- **Study notes:** `SetBPF` maps Go BPF instructions into `unix.SockFprog`; `Waitid` is wrapped through read-poll path with `context.Background()`.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/doc.go`
- **Purpose:** Package doc comment for generated docs and intent signaling.
- **Important symbols/configuration:** Reiterates “foundation package,” build-tag guarding, UNIX/BSD socket focus.
- **Dependencies:** None directly.
- **Integration role:** Maintains consistent API positioning for downstream developers.
- **Risks:** None operational.
- **Study notes:** Aligns with README messaging; useful sanity check for intended abstraction level.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/netns_linux.go`
- **Purpose:** Linux network-namespace switching helper for socket creation.
- **Important symbols/configuration:**
  - `withNetNS(fd, fn)` locks OS thread, sets namespace, runs `fn`, restores namespace.
  - `errNetNSDisabled` sentinel.
  - `netNS` wrapper with `Set/Restore/Close/FD/do`.
- **Dependencies:** `runtime.LockOSThread`, `/proc/.../ns/net`, `unix.Setns`, `errgroup`.
- **Integration role:** Enables `Config.NetNS` behavior in `Socket(...)` without leaking thread-local namespace state.
- **Risks:**
  - Restore failure is severe; code intentionally returns error and may close created conn.
  - Requires privileges/capabilities and kernel namespace support.
- **Study notes:** Namespace-disabled systems are explicitly detected (`os.IsNotExist` on namespace path) and surfaced via sentinel error behavior.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/netns_others.go`
- **Purpose:** Non-Linux stub for namespace support.
- **Important symbols/configuration:** Build tag `!linux`; always returns OS-specific unsupported error.
- **Dependencies:** `runtime.GOOS`, `fmt`.
- **Integration role:** Keeps API uniform while making unsupported behavior explicit.
- **Risks:** Callers must gate `NetNS` use by OS/capability expectations.
- **Study notes:** Prevents silent no-op semantics on non-Linux.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/setbuffer_linux.go`
- **Purpose:** Linux receive/transmit buffer setters with privileged-force fallback behavior.
- **Important symbols/configuration:** Try `SO_RCVBUFFORCE/SO_SNDBUFFORCE`, fallback to `SO_RCVBUF/SO_SNDBUF`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Implements `Conn.SetReadBuffer/SetWriteBuffer` Linux semantics.
- **Risks:** FORCE options fail without elevated privileges; fallback may still be capped by kernel limits.
- **Study notes:** Logic prioritizes best-effort override, then standards-compliant buffer setting.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/setbuffer_others.go`
- **Purpose:** Non-Linux buffer setters.
- **Important symbols/configuration:** Directly uses `SO_RCVBUF` and `SO_SNDBUF`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Cross-platform fallback for buffer tuning API.
- **Risks:** No privileged-force path; effective sizes may differ by OS policy.
- **Study notes:** Simpler semantics than Linux variant.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/typ_cloexec_nonblock.go`
- **Purpose:** Platform constants for socket creation flags where supported.
- **Important symbols/configuration:** Build tag `!darwin`; `flagCLOEXEC=true`, `socketFlags=SOCK_CLOEXEC|SOCK_NONBLOCK`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Used by `socket()` and `Accept()` to set atomic FD safety/nonblocking behavior.
- **Risks:** Assumes per-platform availability handled by build split and runtime fallback in `socket()`.
- **Study notes:** Critical for fork/exec FD-leak avoidance and poller-compatible nonblocking mode.

## `sources/virtualization-containers/podman/vendor/github.com/mdlayher/socket/typ_none.go`
- **Purpose:** Darwin constants indicating no socket-type flag support in this abstraction.
- **Important symbols/configuration:** Build tag `darwin`; `flagCLOEXEC=false`, `socketFlags=0`.
- **Dependencies:** None.
- **Integration role:** Forces `socket()` fallback paths (`CloseOnExec` post-create) on Darwin.
- **Risks:** Relies on separate synchronization (`ForkLock`) to avoid exec-race FD leaks.
- **Study notes:** Explains why Darwin code path differs materially in descriptor setup.


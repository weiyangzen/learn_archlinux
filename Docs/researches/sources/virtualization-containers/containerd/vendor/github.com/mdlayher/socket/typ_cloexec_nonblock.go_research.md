# Research: sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/typ_cloexec_nonblock.go

Source group: `group-028912-c5e8e2cd5ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/CHANGELOG.md`
- Purpose: Release history for `mdlayher/socket`; captures API additions, bug fixes, and Go-version support policy.
- Important symbols/configuration: Version milestones (`v0.1.0`→`v0.5.1`), explicit compatibility breaks (`Go 1.18+` at `v0.4.0`, `Go 1.21+` at `v0.5.0`, temporary `go.mod` rollback in `v0.5.1` to 1.20).
- Dependencies: References commits/PRs/issues for provenance; no runtime deps.
- Integration role: Critical for vendored-upgrade risk assessment in containerd; indicates which APIs are safe to rely on and when behavior changed (context-aware I/O, `FileConn`, `SO_ERROR` connect checks).
- Risks: Misreading version constraints can break builds on older Go toolchains; subtle API changes (e.g., `Sendto` arg order) can introduce runtime bugs.
- Study notes: Treat `v0.3.0+` as the start of context-cancelable I/O semantics; `v0.4.1` ENOTSOCK handling explains mixed FD support in current code.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/LICENSE.md`
- Purpose: MIT license text for vendored package.
- Important symbols/configuration: Standard MIT grant + warranty disclaimer.
- Dependencies: None.
- Integration role: Defines redistribution/compliance terms inside containerd vendor tree.
- Risks: Compliance risk only if copyright/license notice omitted in redistribution.
- Study notes: No technical behavior implications.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/README.md`
- Purpose: High-level scope and usage guidance for `socket` package.
- Important symbols/configuration: Intended as low-level foundation, not end-user app API; build-tag guarding recommended; supports only two newest Go major versions.
- Dependencies: Mentions Go runtime poller integration and `x/sys`-style low-level usage pattern.
- Integration role: Sets architectural intent for consumers like container/network subsystems.
- Risks: Direct app-level use may bypass higher-level safety/ergonomics; missing build tags can cause cross-platform build failures.
- Study notes: Read alongside `doc.go` and `conn.go` for policy + implementation match.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/accept.go`
- Purpose: Non-`accept4` platforms wrapper for `accept(2)`.
- Important symbols/configuration: `sysAccept = "accept"`; rejects non-zero flags with GOOS-specific error.
- Dependencies: `runtime`, `fmt`, `golang.org/x/sys/unix`.
- Integration role: OS-split backend used by `Conn.Accept`.
- Risks: Callers passing flags on unsupported OSes get hard error; portability pitfall.
- Study notes: Complements `accept4.go` build-tag split.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/accept4.go`
- Purpose: `accept4(2)` wrapper for dragonfly/freebsd/illumos/linux.
- Important symbols/configuration: `sysAccept = "accept4"`; accepts flags directly.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Enables atomic `CLOEXEC/NONBLOCK` handling in accept path.
- Risks: Behavior differs from `accept.go` on flag handling, so tests must account for OS variance.
- Study notes: `Conn.Accept` always ORs `socketFlags`; this file is where those flags are actually honored.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/conn.go`
- Purpose: Core abstraction `Conn` over file descriptors with runtime poller integration, deadlines, context cancelation, and syscall wrappers.
- Important symbols/configuration: `Conn`, `Config{NetNS}`, `facts{isStream, zeroReadIsEOF}`, `Socket`, `FileConn`, `New`, `Accept/Connect/Recv*/Send*`, `readT/writeT/controlT`, `ready(err)`, `maxRW`.
- Dependencies: `os`, `syscall`, `context`, `sync/atomic`, `time`, `io`, `golang.org/x/sys/unix`; platform helpers (`withNetNS`, `accept`, buffer setters, socket flag constants).
- Integration role: Main engine used by higher-level protocol packages (netlink/packet/vsock-like) to perform nonblocking I/O with consistent error wrapping and cancellation semantics.
- Risks: Concurrency edge cases around `Close` vs in-flight ops; `SyscallConn` contract left as TODO; deadline manipulation in `rwT` can interact with caller-set deadlines; `FileConn` fallback path appears to call `unix.Dup(fd)` after `FcntlInt` failure, which warrants careful audit for variable use correctness.
- Study notes: `Connect` logic mirrors stdlib poll patterns (`SO_ERROR` + `Getpeername`); ENOTSOCK probing in `New` allows non-socket FDs, which is intentional post-`v0.4.1`.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/conn_linux.go`
- Purpose: Linux-only extensions (KCM ioctl, pidfd, BPF attach/detach, packet stats, waitid).
- Important symbols/configuration: `IoctlKCM*`, `PidfdGetfd`, `PidfdSendSignal`, `SetBPF`, `RemoveBPF`, `SetsockoptPacketMreq`, `GetsockoptTpacketStats*`, `Waitid`.
- Dependencies: `golang.org/x/sys/unix`, `golang.org/x/net/bpf`, `unsafe`, `context`.
- Integration role: Adds Linux-specific control-plane features needed by advanced container/network process management.
- Risks: `unsafe.Pointer` use in BPF setup; kernel/version capability variance for KCM/pidfd/tpacket APIs; empty BPF filter explicitly invalid.
- Study notes: `PidfdGetfd`/`IoctlKCMClone` return wrapped `Conn`, preserving poller semantics for derived FDs.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/doc.go`
- Purpose: Package-level documentation mirror of README intent.
- Important symbols/configuration: Scope statement: low-level BSD-socket APIs, build-tag guarded usage.
- Dependencies: None (doc only).
- Integration role: Go doc entrypoint for vendored package.
- Risks: None technical.
- Study notes: Confirms package is infrastructure layer, not direct app transport API.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/netns_linux.go`
- Purpose: Linux network-namespace switching helper for socket creation.
- Important symbols/configuration: `withNetNS`, `netNS` type, `errNetNSDisabled`, `threadNetNS`, `Set/Restore/FD/Close`, thread pinning via `runtime.LockOSThread`.
- Dependencies: `golang.org/x/sys/unix`, `golang.org/x/sync/errgroup`, `runtime`, `os`, `errors`, `fmt`.
- Integration role: Used by `Socket(..., cfg)` when `Config.NetNS != 0` to create sockets in target namespace safely.
- Risks: Thread-local namespace poisoning if restore fails; requires privileges (`setns`); behavior depends on `/proc/.../ns/net` availability.
- Study notes: Design intentionally handles “netns disabled” as explicit error when requested, but best-effort behavior when not explicitly set is implemented higher in `Socket`.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/netns_others.go`
- Purpose: Non-Linux stub for namespace switching.
- Important symbols/configuration: `withNetNS` always returns GOOS-specific unsupported error.
- Dependencies: `fmt`, `runtime`.
- Integration role: Keeps API surface uniform while preventing unsupported behavior.
- Risks: Cross-platform code must guard `NetNS` usage or handle runtime error.
- Study notes: This is the fallback path if callers set `Config.NetNS` off Linux.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/setbuffer_linux.go`
- Purpose: Linux buffer sizing with privileged-force fallback.
- Important symbols/configuration: `setReadBuffer` uses `SO_RCVBUFFORCE` then `SO_RCVBUF`; `setWriteBuffer` uses `SO_SNDBUFFORCE` then `SO_SNDBUF`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Backing implementation for public `SetReadBuffer/SetWriteBuffer`.
- Risks: Privileged options may fail silently into non-force path; observed buffer sizes may differ from requested due to kernel policy.
- Study notes: Behavior aligns with README-style “low-level but practical” design.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/setbuffer_others.go`
- Purpose: Non-Linux buffer setters.
- Important symbols/configuration: Uses only `SO_RCVBUF` / `SO_SNDBUF`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Cross-platform implementation for same public methods.
- Risks: No force options; caller expectations should account for OS limits.
- Study notes: Simple parity layer to keep API stable.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/typ_cloexec_nonblock.go`
- Purpose: Platform constant definition for socket creation flags (non-darwin).
- Important symbols/configuration: `flagCLOEXEC=true`, `socketFlags=SOCK_CLOEXEC|SOCK_NONBLOCK`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Consumed by `socket()` and `Accept()` for atomic FD safety/nonblocking setup.
- Risks: Depends on kernel support; `conn.go` has fallback for older kernels.
- Study notes: Key to race-avoidance story around fork/exec inheritance.

## `sources/virtualization-containers/containerd/vendor/github.com/mdlayher/socket/typ_none.go`
- Purpose: Darwin constant variant with no socket-type flags.
- Important symbols/configuration: `flagCLOEXEC=false`, `socketFlags=0`.
- Dependencies: None.
- Integration role: Forces explicit `CloseOnExec` fallback paths in `conn.go`.
- Risks: More reliance on follow-up syscalls vs atomic creation flags.
- Study notes: Explains why Darwin path needs extra handling in `socket()`/`FileConn()`.


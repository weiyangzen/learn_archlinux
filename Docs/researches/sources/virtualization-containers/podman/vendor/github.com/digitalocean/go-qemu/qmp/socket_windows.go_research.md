# Research: sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket_windows.go

Source group: `group-035220-f3439edfbbf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/README.md)
- **Purpose:** Usage guide for the `qmp` package: connection options (libvirt RPC, `virsh`, direct socket), command execution, and event streaming.
- **Important symbols/configuration:** Demonstrates `NewLibvirtRPCMonitor`-style RPC flow, `NewLibvirtMonitor` via `virsh`, and `NewSocketMonitor(network, addr, timeout)` with explicit connect/disconnect lifecycle.
- **Dependencies:** QEMU with QMP enabled; optionally libvirt daemon/socket or `virsh`; Go networking (`net.DialTimeout`) and JSON parsing in consumers.
- **Integration role:** Entry-point documentation for vendored consumers (here, Podman tree) to pick the transport matching their virtualization control plane.
- **Risks:** Examples intentionally omit error handling; docs use legacy HTTP links and include minor typo/terminology drift (“proxing”); snippet naming may drift from current API naming across versions.
- **Study notes:** Core model is consistent across drivers: `Connect()` -> `Run()`/`Events()` -> `Disconnect()`.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/qmp.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/qmp.go)
- **Purpose:** Defines package-level protocol contracts and shared data types for QMP monitors.
- **Important symbols/configuration:** `Monitor` interface (`Connect`, `Disconnect`, `Run`, `Events`), `Command`, `Event`, `Version`, `ErrEventsNotSupported`, and internal `response` with `Err()` helper.
- **Dependencies:** Standard library only (`context`, `errors`, `fmt`).
- **Integration role:** Abstraction seam that allows multiple backends (`libvirt` RPC and direct socket) to be used interchangeably by higher layers.
- **Risks:** `response.Err()` only surfaces `error.desc` (drops `error.class`); `Event.Data` is `map[string]interface{}` so downstream type assertions are required.
- **Study notes:** `Version.String()` normalizes QEMU version formatting for logging/diagnostics.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/rpc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/rpc.go)
- **Purpose:** `Monitor` implementation that proxies QMP through libvirt’s RPC protocol.
- **Important symbols/configuration:** `LibvirtRPCMonitor` (`l *libvirt.Libvirt`, `Domain`), constructor `NewLibvirtRPCMonitor(domain, conn)`, `Events(ctx)`, `Run(cmd)`, and `qmpEvent` converter.
- **Dependencies:** `github.com/digitalocean/go-libvirt`, plus `net`, `context`, `encoding/json`.
- **Integration role:** Adapter for libvirt-managed VMs where direct QMP socket access is not used/exposed.
- **Risks:** Event conversion failure (`qmpEvent` unmarshal error) breaks streaming loop and closes channel without returning async error detail; correct `Domain` naming is critical.
- **Study notes:** Event timestamps/details are mapped from libvirt `DomainEvent` into generic QMP `Event`, preserving cross-driver API shape.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket.go)
- **Purpose:** Direct QMP socket transport implementation, including handshake, command/response multiplexing, async event streaming, and optional FD passing.
- **Important symbols/configuration:** `SocketMonitor` fields (`Version`, `Capabilities`, `mu`, `stream`, `listeners`, `events`), `qmpCapabilities` constant, constructors `NewSocketMonitor`/`Listen`, and methods `Connect`, `Events`, `Run`, `RunWithFile`.
- **Dependencies:** Standard libs (`net`, `bufio`, `encoding/json`, `sync/atomic`, etc.) and platform helper `getUnixRights`.
- **Integration role:** Backend for non-libvirt QEMU deployments; foundational path for low-level QMP access.
- **Risks:** Single reader goroutine can block if event channel consumer is slow/unread (shared path for responses/events); `bufio.Scanner` token limit may truncate unusually large frames; `Events()` increments listener count on each call with no decrement except disconnect.
- **Study notes:** Concurrency safety is intentional for commands (`mu` serializes `Run*`), preventing response interleaving between concurrent requests.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket_unix.go)
- **Purpose:** Unix-specific implementation of out-of-band FD rights payload generation.
- **Important symbols/configuration:** `getUnixRights(file *os.File) []byte` using `unix.UnixRights(int(file.Fd()))`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Enables `RunWithFile` FD passing over Unix domain sockets.
- **Risks:** Only meaningful for Unix sockets; correctness depends on caller providing valid open file descriptors.
- **Study notes:** Build tag `!windows` ensures platform split is compile-time, not runtime.

## [sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-qemu/qmp/socket_windows.go)
- **Purpose:** Windows stub for `getUnixRights`.
- **Important symbols/configuration:** `getUnixRights` returns `nil`.
- **Dependencies:** `os` only.
- **Integration role:** Keeps cross-platform build compatibility while effectively disabling Unix FD-passing behavior on Windows.
- **Risks:** `RunWithFile` is functionally unsupported on Windows paths; callers must handle capability/platform mismatch.
- **Study notes:** Build tag `windows` complements Unix file to provide identical API surface across OSes.


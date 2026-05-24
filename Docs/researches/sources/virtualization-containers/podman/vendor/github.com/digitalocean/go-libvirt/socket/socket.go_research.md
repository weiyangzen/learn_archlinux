# Research: sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/socket.go

Source group: `group-035217-cc5279415e56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/socket.go`

- **Purpose:** Implements the libvirt RPC transport layer: connection lifecycle, packet framing/encoding, read loop, and routing of decoded responses/events to a higher-level `Router`.
- **Important symbols/configuration:** `Socket`, `Header`, `packet`; status constants (`StatusOK`, `StatusError`, `StatusContinue`); type constants (`Call`, `Reply`, `Message`, `Stream`, `CallWithFDs`, `ReplyWithFDs`); `disconnectTimeout = 5s`; `SendStream` chunk cap `4*MiB - unsafe.Sizeof(_p)`.
- **Dependencies:** Go stdlib (`net`, `io`, `bufio`, `encoding/binary`, `sync`, `syscall`, `time`, `unsafe`) plus `internal/constants.ProtocolVersion`. External behavior is abstracted via `Dialer` and `Router` interfaces.
- **Integration role:** This is the wire-level adapter between libvirt RPC callers and the underlying socket; higher layers provide request serialization and callback routing, while this file handles framing, I/O, and async receive dispatch.
- **Key behavior notes:** `Connect()` initializes buffered I/O and starts `listenAndRoute()` goroutine; `Disconnect()` closes `net.Conn` and waits for `disconnected` channel closure; `listen()` repeatedly reads `[len][header][payload]` and calls `router.Route(h, buf)`; `SendPacket()` writes big-endian packet header/payload; `SendStream()` sends multi-packet stream with continue/end/error statuses.
- **Risks/edge cases:** No explicit max incoming packet-length validation before allocation (`make([]byte, size)`), so malformed/hostile length can cause memory pressure; malformed packet handling uses `continue` (may lose framing sync repeatedly); transient read errors are retried immediately (possible tight loop); concurrency window exists between disconnected check and write (expected to surface as write error).
- **Study notes:** Trace protocol invariants around `Len` (includes length field + header + payload), and verify `unsafe.Sizeof` assumptions (`Len`+`Header`) when reasoning about compatibility/perf.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/units.go`

- **Purpose:** Defines readable byte-size constants used by socket code.
- **Important symbols/configuration:** `B = 1`, `KiB = 1024 * B`, `MiB = 1024 * KiB`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Shared unit constants, notably used by streaming packet-size calculation in `SendStream`.
- **Risks/edge cases:** Minimal; risk is mostly misuse (assuming SI 1000-based units instead of binary 1024-based).
- **Study notes:** Keep unit semantics in mind when auditing size limits and buffer tuning across the package.


# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/udp/udpproxy/udp_proxy.go

Source group: `group-035465-92451e31b6af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/udp/udpproxy/udp_proxy.go`

### Purpose
Implements a userspace UDP forwarding proxy (vendored from Docker libnetwork) used to relay datagrams between a listening UDP socket and backend UDP endpoint(s), with lightweight per-client connection tracking so replies can be routed back to the correct client.

### Important Symbols / Configuration
- `UDPConnTrackTimeout = 90 * time.Second`
  - Idle timeout for backend-side per-client tracked UDP connections (via read deadlines in reply loop).
- `UDPBufSize = 65507`
  - Max safe UDP payload size buffer.
- `connTrackKey`
  - Map key for client identity: split IP into `IPHigh`/`IPLow` + `Port` (supports IPv4/IPv6 deterministic keying).
- `newConnTrackKey(*net.UDPAddr) *connTrackKey`
  - Normalizes client address into key.
- `connTrackMap map[connTrackKey]*net.UDPConn`
  - Tracks client->backend UDPConn association.
- `UDPProxy`
  - Core struct:
    - `Listener *net.UDPConn`: inbound client-facing socket.
    - `BackendDial func() (*net.UDPConn, error)`: factory for backend connection.
    - `LogWriter io.Writer`: error/stop logging sink.
    - `connTrackTable` + `connTrackLock`: shared state.
- `Run()`
  - Main receive/forward loop; creates conntrack entries on first packet from a client.
- `replyLoop(...)`
  - Per-client goroutine reading backend replies and writing to original client; removes conntrack entry on exit.
- `Close()`
  - Closes listener and all tracked backend conns.
- `isClosedError(error) bool`
  - String-suffix check for closed-connection detection.

### Dependencies
- Standard library only: `net`, `time`, `sync`, `syscall`, `encoding/binary`, `io`, `fmt`, `strings`.
- Behavioral dependency on Go net error text (`"use of closed network connection"`), due to lack of exported sentinel.

### Integration Role
- Lives under RootlessKit’s builtin parent UDP port forwarding path.
- Acts as transport bridge in rootless/container port publishing: parent process listens on host-side UDP port, forwards to backend (likely container/network namespace endpoint), and multiplexes replies per client source tuple.

### Risks / Edge Cases
- Fragile closed-socket detection via error string suffix in `isClosedError`.
- Uses `goto again` for `ECONNREFUSED` in reply path; intentional but subtle control flow.
- Per-client goroutine/connection model can scale poorly under high source-cardinality UDP traffic.
- Fixed large buffer allocation (65KB) per active loop/goroutine may add memory pressure.
- Partial write loops exist for UDP writes; usually UDP writes are atomic, but loop is defensive.
- Conntrack key is only IP+port (no zone/interface metadata for scoped IPv6 addresses).

### Study Notes
- Read alongside caller wiring of `BackendDial` to understand destination semantics and lifecycle ownership.
- Compare with TCP proxy sibling implementation to see shared shutdown/logging patterns.
- If auditing reliability, focus on:
  - conntrack churn behavior under bursty clients,
  - timeout suitability (`90s`) for expected traffic patterns,
  - shutdown races between `Run`, `replyLoop`, and `Close`.


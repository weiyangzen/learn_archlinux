# Research: sources/virtualization-containers/moby/cmd/docker-proxy/network_proxy_linux_test.go

Source group: `group-032369-b25ebf134215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/cmd/docker-proxy/main_linux.go`

- **Purpose**: Linux entrypoint for `docker-proxy`; parses CLI/reexec flags, constructs protocol-specific proxy (`tcp`/`udp`/`sctp`), reports startup status to parent via inherited pipe FD, then runs until stopped.
- **Important symbols/config**
  - `parentPipeFd=3`, `listenSockFd=4`: inherited FDs contract with caller.
  - `ProxyConfig`: protocol, host/container IP+port, optional inherited listening socket.
  - `parseFlags()`: supports `-proto`, `-host-ip`, `-host-port`, `-container-ip`, `-container-port`, `-use-listen-fd`, `-v|--version`.
  - `newProxy()`: protocol switch; either consumes fd-based listener or binds directly for backward compatibility.
  - UDP setup enables destination-control messages (`IP_PKTINFO` / `IPV6_RECVPKTINFO`) when creating listener itself.
- **Dependencies**
  - Stdlib: `flag`, `net`, `os`, `syscall`, `os/signal`.
  - External: `github.com/ishidawataru/sctp`, `golang.org/x/net/ipv4`, `ipv6`, and `dockerversion`.
- **Integration role**: Adapts daemon reexec contract to concrete proxy implementations; performs lifecycle handshake (`"0\n"` success, `"1\n<err>"` failure) with parent.
- **Risks/edge cases**
  - Minimal flag validation here (e.g., negative ports) relies on caller correctness.
  - `handleStopSignals` calls `os.Exit(0)` from goroutine after `p.Close()`, which is abrupt but intentional.
  - FD assumptions are strict; mismatched inherited descriptors fail at startup.
- **Study notes**: Key file for process contract and protocol dispatch; pair with `udp_proxy_linux.go` to understand why control-message socket options are required.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/network_proxy_linux_test.go`

- **Purpose**: End-to-end proxy behavior tests across TCP/UDP/SCTP, IPv4/IPv6, dual-stack, half-close semantics, listener-FD and no-listener paths, plus UDP backend-unreachable resilience.
- **Important symbols/config**
  - `EchoServer` abstraction with `StreamEchoServer` and `UDPEchoServer`.
  - Listener helpers: `tcpListener`, `udpListener`, `sctpListener` (SCTP uses raw `unix` socket setup and fd duplication).
  - `testProxyAt`: generic client write/read validation and optional TCP half-close.
  - `hopefullyFreePort=25587`: fixed likely-free port for “no listener / backend absent” scenarios.
- **Dependencies**
  - Stdlib networking/testing + `time`.
  - External: `sctp`, `golang.org/x/sys/unix`, `gotest.tools/v3/assert`.
- **Integration role**: Validates `newProxy` wiring and runtime behavior for all supported protocols and socket acquisition modes.
- **Risks/edge cases**
  - Port-collision flakiness possible due to fixed “hopefully free” port.
  - SCTP tests depend on kernel/module support; may fail in environments without SCTP.
  - Timing-sensitive behavior (deadlines, startup races) can be CI-fragile.
- **Study notes**: This file is the best behavioral spec for expected proxy semantics, especially half-close and fallback listener creation.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/proxy_linux.go`

- **Purpose**: Defines shared proxy abstractions/constants used by protocol implementations.
- **Important symbols/config**
  - `ipVersion` (`"4"`/`"6"` as `ip4`/`ip6`) for network string construction and branch logic.
  - `Proxy` interface with `Run()` and `Close()`.
- **Dependencies**: No external imports.
- **Integration role**: Contract boundary allowing `main_linux.go` to treat TCP/UDP/SCTP proxies uniformly.
- **Risks/edge cases**: Interface is intentionally minimal; lifecycle semantics (graceful vs abrupt close) vary by implementation.
- **Study notes**: Read first to frame all other proxy files.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/sctp_proxy_linux.go`

- **Purpose**: SCTP proxy implementation forwarding bidirectional stream traffic between frontend listener and backend SCTP endpoint.
- **Important symbols/config**
  - `SCTPProxy` fields: frontend listener, frontend addr, backend addr.
  - `clientLoop`: dials backend, wraps both sides with `SCTPSndRcvInfoWrappedConn`, runs dual `io.Copy` brokers, coordinates shutdown via waitgroup + `quit`.
  - `Run`: accept loop spawning per-client goroutines.
- **Dependencies**
  - Stdlib: `io`, `log`, `net`, `sync`.
  - External: `github.com/ishidawataru/sctp`.
- **Integration role**: Implements `Proxy` for SCTP branch selected in `newProxy`.
- **Risks/edge cases**
  - Uses goroutine-per-connection model without explicit limits.
  - Logging on backend dial failure but no retry/backoff for that client session.
  - Shutdown coordination depends on close behavior of wrapped conns; potential blocking avoided by explicit close+wait.
- **Study notes**: Very similar structure to TCP proxy, but SCTP-specific wrapping is crucial for ancillary SCTP send/recv metadata handling.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/tcp_proxy_linux.go`

- **Purpose**: TCP stream proxy implementation with proper half-close propagation.
- **Important symbols/config**
  - `TCPProxy` fields mirror SCTP/TCP topology.
  - `clientLoop` brokers both directions with `io.Copy`; after copy calls `from.CloseRead()` and `to.CloseWrite()` to preserve half-close semantics.
  - `Run` accept loop + per-connection goroutine.
- **Dependencies**: Stdlib only (`io`, `log`, `net`, `sync`).
- **Integration role**: `Proxy` implementation for TCP selected by `newProxy`.
- **Risks/edge cases**
  - No connection accounting/throttling; heavy load may increase goroutine/socket pressure.
  - Accept-loop exit logs on listener close; normal shutdown and error paths share similar log style.
- **Study notes**: Half-close behavior here is explicitly tested (`TestTCP4ProxyHalfClose`) and is a key difference from naive `io.Copy` proxies.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/udp_proxy_linux.go`

- **Purpose**: Stateful UDP proxy with per-client connection tracking and source-address preservation for replies.
- **Important symbols/config**
  - `DefaultConnTrackTimeout=90s`, `UDPBufSize=65507`.
  - `connTrackKey`: IP split into `IPHigh/IPLow` + port for map key stability across v4/v6.
  - `connTrackEntry`: wraps backend `UDPConn`, `lastW`, and mutex for safe write/close coordination.
  - `UDPProxy` fields include `connTrackTable`, global lock, timeout, ip version.
  - `Run`: reads datagrams with OOB control messages, creates/reuses backend-connected UDP sockets per client, forwards to backend.
  - `replyLoop`: reads backend replies and writes back with `WriteMsgUDP` + crafted control message (`Src=original destination`) to keep expected source IP.
  - `readDestFromCmsg`: parses destination from OOB; tolerates `"invalid header length"` for mixed-version upgrade/downgrade cases.
- **Dependencies**
  - Stdlib: `net`, `sync`, `syscall`, `time`, `errors`, `encoding/binary`, `os`, `log`.
  - External: `golang.org/x/net/ipv4`, `ipv6`.
- **Integration role**: Most complex proxy; enables Docker UDP published-port behavior correctness under multi-IP/dual-stack conditions.
- **Risks/edge cases**
  - Concurrency discipline is strict (`connTrackLock` before `cte.mu`); violations would deadlock.
  - Map growth bounded by timeout-based GC; high client churn can still create temporary pressure.
  - Handles queued `ECONNREFUSED` carefully to avoid dropping current datagram.
  - Fallback on malformed control message may return wrong source IP in some upgrade edge paths (explicitly documented).
- **Study notes**: Core logic is conntrack lifecycle + OOB control-message handling; these are the critical areas for correctness and regressions.

---

### `sources/virtualization-containers/moby/cmd/docker-proxy/udp_proxy_linux_test.go`

- **Purpose**: Regression test for one-sided UDP flow: ensure conntrack entry is retained while client keeps writing, even if backend never replies.
- **Important symbols/config**
  - `TestUDPOneSided`: sets `proxy.connTrackTimeout=1s`, sends repeated client datagrams every 100ms, verifies backend sees stable source port, waits `2*timeout`, then verifies source port changes (entry GC and recreated).
- **Dependencies**
  - Stdlib: `net`, `testing`, `time`.
  - External: `gotest.tools/v3/assert`.
- **Integration role**: Validates nuanced timeout behavior implemented in `replyLoop` with `lastWrite()` check.
- **Risks/edge cases**
  - Timing-dependent test could be flaky on heavily loaded environments.
  - Assumes predictable local UDP behavior/port allocation semantics.
- **Study notes**: This is a focused proof of conntrack GC policy; pair directly with `replyLoop` deadline and `lastWrite` logic in `udp_proxy_linux.go`.


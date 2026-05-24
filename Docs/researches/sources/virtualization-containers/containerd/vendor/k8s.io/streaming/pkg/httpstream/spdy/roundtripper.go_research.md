# Research: sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/spdy/roundtripper.go

Source group: `group-029412-5217770911f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/spdy/connection.go`

**Purpose**
- Wraps `*spdystream.Connection` behind `httpstream.Connection` and tracks SPDY streams lifecycle (create, register, remove, close).
- Provides optional periodic SPDY pinging to keep idle upgraded connections alive through intermediaries.

**Important symbols / configuration**
- `type connection`: owns `conn`, `streams` map, `newStreamHandler`, `ping` func.
- `NewClientConnection*` / `NewServerConnection*`: constructors; server variant installs inbound stream handler.
- `createStreamResponseTimeout = 30 * time.Second`: hard timeout waiting for stream ACK (`WaitTimeout`).
- `Close()`: resets all tracked streams first, then closes underlying SPDY connection.
- `newSpdyStream()`: calls handler, rejects via `Reset()` on error, otherwise registers and replies.
- `sendPings(period)`: ticker loop until `CloseChan()` closes.

**Dependencies**
- External SPDY engine: `github.com/moby/spdystream`.
- Kubernetes streaming abstraction: `k8s.io/streaming/pkg/httpstream`.
- Logging: `k8s.io/klog/v2`.

**Integration role**
- Core runtime object used after HTTP Upgrade; bridges raw SPDY transport to Kubernetes-style multiplexed stream APIs.

**Risks / edge cases**
- `streams` bookkeeping relies on callers invoking `RemoveStreams`; missed removal can retain stale entries.
- `CreateStream` timeout returns error without explicit local cleanup of the half-open stream object.
- `newStreamHandler` is synchronous in serve path; slow handler can delay incoming stream processing.

**Study notes**
- This file is stream lifecycle/state management; protocol negotiation and dialing live in `roundtripper.go` and `upgrade.go`.

---

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/spdy/roundtripper.go`

**Purpose**
- Client-side HTTP upgrade transport for SPDY/3.1 with support for direct dial, HTTP/HTTPS proxy, SOCKS5 proxy, or custom `UpgradeTransport`.
- Validates upgrade response and builds `httpstream.Connection`.

**Important symbols / configuration**
- `type SpdyRoundTripper`:
  - `tlsConfig`, `Dialer`, `proxier`, `pingPeriod`, `upgradeTransport`, and stored `conn`.
- `RoundTripperConfig`: central config (`TLS`, `Proxier`, `PingPeriod`, `UpgradeTransport`).
- `NewRoundTripperWithConfig`: enforces `UpgradeTransport` mutual exclusivity with `TLS`/`Proxier`; defaults proxier to NO_PROXY-CIDR-aware wrapper.
- `newProxierWithNoProxyCIDR`: preserves CIDR entries in `NO_PROXY/no_proxy` (via `ParseCIDRSloppy`).
- `RoundTrip`: injects upgrade headers, dials, writes request, parses raw HTTP response.
- `NewConnection`: checks `101` + upgrade headers, returns `NewClientConnectionWithPings(...)`.
- `dialURLWithTransport` / `dialerFor` / `tlsConfigForTransport`: extract dial/TLS behavior from custom transports.

**Dependencies**
- Networking/TLS/std HTTP (`net`, `net/http`, `crypto/tls`, `httputil`).
- SOCKS5: `golang.org/x/net/proxy`.
- K8s utilities: `k8s.io/streaming/pkg/httpstream`, `k8s.io/utils/net`.

**Integration role**
- Entry point on client side for exec/attach/portforward-style SPDY upgrades; hands off established socket to `connection.go`.

**Risks / edge cases**
- `SpdyRoundTripper` is effectively single-use (`s.conn` mutable shared state); comments acknowledge not fully concurrent-safe.
- In `dialWithHttpProxy`, condition `if response != nil && response.StatusCode >= 300 || response.StatusCode < 200` has precedence ambiguity and can dereference `response` when nil.
- `dialURLWithTransport` sets `InsecureSkipVerify: true` when TLS config unavailable on HTTPS path; compatibility-oriented but security-sensitive fallback.
- Uses deprecated `httputil.NewProxyClientConn`/`ErrPersistEOF` (intentional, lint-suppressed).

**Study notes**
- `supportsHTTP11` and ALPN handling force/ensure HTTP/1.1 compatibility for SPDY upgrade path over TLS.
- `upgradeErrorMessage` tries JSON status decoding first, then raw body text for clearer upgrade failures.

---

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/spdy/upgrade.go`

**Purpose**
- Server-side HTTP response upgrader to SPDY/3.1, returning an `httpstream.Connection` for multiplexed streams.
- Handles HTTP hijack and wraps hijacked connection to preserve already-buffered request bytes.

**Important symbols / configuration**
- `HeaderSpdy31 = "SPDY/3.1"`: protocol token used in upgrade headers.
- `type responseUpgrader{ pingPeriod time.Duration }`: configurable ping cadence.
- `type connWrapper`: `net.Conn` + `bufio.Reader` wrapper; `Read` drains buffered data first, `Close` marks atomic closed state.
- `UpgradeResponse(...)`:
  - Validates `Connection: Upgrade` and `Upgrade: SPDY/3.1`.
  - Hijacks response writer.
  - Writes `101 Switching Protocols`.
  - Builds `NewServerConnectionWithPings(...)`.

**Dependencies**
- HTTP primitives (`net/http`, `http.Hijacker`), concurrency atomics, and k8s runtime error handling (`k8s.io/streaming/pkg/runtime`).

**Integration role**
- Server counterpart to `roundtripper.go`; performs protocol switch and instantiates stream-managed SPDY connection (`connection.go`).

**Risks / edge cases**
- Strict header matching can fail with nonstandard/proxy-modified upgrade headers.
- Requires `http.Hijacker`; incompatible with response writers that do not support hijacking.
- On connection creation failure post-`101`, client already saw protocol switch; recovery depends on connection closure and client behavior.

**Study notes**
- `connWrapper` is critical correctness glue: without it, bytes already buffered by `bufio.Reader` after hijack could be lost to SPDY parser.


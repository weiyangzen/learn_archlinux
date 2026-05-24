# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/fallback/s2a_fallback.go

Source group: `group-033436-567685d46275`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/fallback/s2a_fallback.go`

**Purpose**
- Provides default TLS-based fallback behavior when S2A client-side handshake fails.
- Exposes two fallback paths:
  - gRPC credential handshake fallback (`ClientHandshake` function).
  - Generic TLS dialer + address fallback for HTTP/S2A dial context wiring.

**Important Symbols / Configuration**
- Constants:
  - `alpnProtoStrH2 = "h2"`, `alpnProtoStrHTTP = "http/1.1"`, `defaultHTTPSPort = "443"`.
- TLS configs:
  - `FallbackTLSConfigGRPC`: TLS 1.3 minimum, no session cache, ALPN only `h2`.
  - `FallbackTLSConfigHTTP`: TLS 1.3 minimum, no session cache, ALPN `h2` and `http/1.1`.
- Type:
  - `type ClientHandshake func(ctx, targetServer, conn, err) -> (net.Conn, credentials.AuthInfo, error)`.
- Constructors:
  - `DefaultFallbackClientHandshakeFunc(fallbackAddr)` builds a closure that dials fallback TLS and returns `credentials.TLSInfo`.
  - `DefaultFallbackDialerAndAddress(fallbackAddr)` returns `*tls.Dialer` + normalized address.
- Helper:
  - `processFallbackAddr` validates non-empty and appends `:443` when port missing.

**Dependencies**
- Standard library: `context`, `crypto/tls`, `fmt`, `net`.
- gRPC: `google.golang.org/grpc/credentials`, `google.golang.org/grpc/grpclog`.

**Integration Role**
- Intended to plug into `s2a.ClientOptions.FallbackOpts`:
  - `FallbackClientHandshakeFunc` for transport credentials path.
  - `FallbackDialer` (`Dialer` + `ServerAddr`) for S2A dial-TLS-context path.
- On successful fallback handshake, original connection passed to S2A path is explicitly closed.

**Risks / Behavioral Notes**
- `processFallbackAddr` uses `net.SplitHostPort`; malformed host:port strings may be interpreted as “no port” and get `:443` appended.
- Returned fallback connection is assumed to be `*tls.Conn`; non-TLS dialer implementations cause error.
- Uses OS root trust only (no custom root pool here), so private PKI endpoints may fail verification unless OS trust is configured.
- Fallback error wraps both fallback dial failure and original S2A error, which is useful but may expose target details in logs/errors.
- `conn.Close()` result is ignored; close failures are silent.

**Study Notes**
- Design intentionally enforces stronger defaults: TLS 1.3 minimum and disabled session resumption (`ClientSessionCache: nil`).
- ALPN differs by use case (gRPC-only vs HTTP-compatible), reflecting transport-specific negotiation needs.
- `grpclog.V(1)` gates verbose diagnostics, while some failures are logged unconditionally with `Infof`.


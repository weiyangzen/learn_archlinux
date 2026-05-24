# Research: sources/virtualization-containers/containerd/vendor/k8s.io/client-go/transport/websocket/roundtripper.go

Source group: `group-029378-49d78f46ad7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/client-go/transport/websocket/roundtripper.go`

### Purpose
Implements a Kubernetes client-go WebSocket transport `http.RoundTripper` that:
1. Converts HTTP(S) requests into WS/WSS upgrade dials.
2. Stores the negotiated `gorilla/websocket` connection for later stream use.
3. Wraps handshake failures into `httpstream.UpgradeFailureError` with richer server-status detail (including `metav1.Status` decoding when possible).

### Important symbols and configuration
- `type RoundTripper`
  - Fields:
    - `TLSConfig *tls.Config`
    - `Proxier func(*http.Request) (*url.URL, error)`
    - `Conn *gwebsocket.Conn` (set after successful `RoundTrip`)
  - Implements:
    - `http.RoundTripper`
    - `utilnet.TLSClientConfigHolder`
- `ConnectionHolder` interface
  - `DataBufferSize() int` and `Connection() *websocket.Conn`
- `RoundTrip(request *http.Request)`
  - Reads subprotocol list from `Sec-WebSocket-Protocol` (`wsstream.WebSocketProtocolHeader`)
  - Builds `gwebsocket.Dialer` with proxy/TLS/buffer sizes (`32KiB + 1024`)
  - Rewrites URL scheme `http->ws`, `https->wss`
  - On `ErrBadHandshake`, returns `UpgradeFailureError` and attempts to parse body as `metav1.Status`
  - Validates negotiated subprotocol is one of requested protocols
- `RoundTripperFor(config *rest.Config)`
  - Derives transport config, TLS config, proxy (defaults to env proxy + no-proxy CIDR support)
  - Wraps websocket roundtripper with standard client-go HTTP wrappers (auth, headers, etc.)
- `Negotiate(...)`
  - Injects protocol list into request header, calls `RoundTrip`, closes `resp.Body`, returns stored websocket connection

### Dependencies
- External:
  - `github.com/gorilla/websocket` for dialing and connection object
- Kubernetes/apimachinery/client-go/streaming:
  - `rest.Config`, `transport.TLSConfigFor`, `transport.HTTPWrappersForConfig`
  - `httpstream.UpgradeFailureError`
  - `wsstream.WebSocketProtocolHeader`
  - `metav1.Status`, `apierrors.StatusError`, runtime/serializer for decoding status payloads
- Net/stdlib:
  - `net/http`, `net/url`, `crypto/tls`, `io`, `errors`, `strings`, `fmt`

### Integration role
This is the WS upgrade bridge used by client-go streaming-style operations that need a negotiated websocket connection while still honoring normal REST transport behavior (TLS/auth/proxy wrappers). `RoundTripperFor` + `Negotiate` form the expected construction/handshake path.

### Risks and edge cases
- **Not reusable by design**: struct comment says `RoundTripper must not be reused`; it keeps mutable `Conn` state.
- **Request mutation**: `RoundTrip` deletes protocol header and mutates URL scheme in-place; callers reusing request objects may be surprised.
- **Protocol negotiation strictness**: connection is closed if returned subprotocol not in requested list.
- **Error-body handling limit**: only first `64KiB` of handshake error body is read.
- **Response-body close path**: `Negotiate` treats response body close failure as fatal and closes connection.
- **Concurrency**: shared `RoundTripper` instance across concurrent requests could race on `Conn`.

### Study notes
- Handshake failure normalization into `UpgradeFailureError` is important for fallback logic in higher layers.
- `statusScheme`/`statusCodecs` are intentionally minimal, only registering unversioned `metav1.Status` for decode.
- Buffer size includes `+1024` overhead due to channel-indicator byte in multiplexed stream framing comments (implementation rationale captured inline).


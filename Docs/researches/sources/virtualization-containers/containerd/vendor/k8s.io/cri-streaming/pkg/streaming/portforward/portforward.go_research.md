# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/portforward/portforward.go

Source group: `group-029397-f6462a4b26cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `constants.go`
- **Purpose**: Centralizes protocol/header/string constants for CRI/Kubernetes port-forward stream negotiation and per-stream metadata.
- **Important symbols/config**:
  - `ProtocolV1Name = "portforward.k8s.io"` and `SupportedProtocols = []string{ProtocolV1Name}` define SPDY subprotocol support.
  - WebSocket-SPDY tunneling constants: `WebsocketsSPDYTunnelingPrefix`, `KubernetesSuffix`, `WebsocketsSPDYTunnelingPortForwardV1`.
  - Header keys: `PortHeader` (`"port"`), `PortForwardRequestIDHeader` (`"requestID"`), `StreamType` (`"streamType"`).
  - Stream type values: `StreamTypeData`, `StreamTypeError`.
- **Dependencies**: No imports; consumed by HTTP and WebSocket handlers in this package.
- **Integration role**: Provides shared wire-contract literals so request parsing and stream pairing stay consistent across transports.
- **Risks**: Literal changes are wire-incompatible; renaming headers/protocol tokens breaks client/server interoperability.
- **Study notes**: Treat as protocol surface area; check all client-side usages before touching any constant.

### `httpstream.go`
- **Purpose**: Implements SPDY/httpstream port-forward server path, including handshake, stream validation, stream pairing, and forwarding execution.
- **Important symbols/config**:
  - `handleHTTPStreams(...)`: performs `httpstream.Handshake`, upgrades via `spdy.NewResponseUpgrader`, sets idle timeout, launches handler loop.
  - `httpStreamReceived(...)`: validates `port` and `streamType` headers before accepting stream.
  - `httpStreamHandler`: owns connection, pending stream channel, `requestID -> httpStreamPair` map, and timeout config.
  - `requestID(...)`: uses `requestID` header; fallback heuristic for old clients derives pseudo-ID from stream identifiers.
  - `monitorStreamPair(...)`: enforces `streamCreationTimeout`; writes timeout errors to error stream when possible.
  - `portForward(...)`: calls `PortForwarder.PortForward`, writes failures to error stream, resets streams on failure.
  - `httpStreamPair.add(...)`: enforces one data + one error stream per request.
- **Dependencies**:
  - `k8s.io/streaming/pkg/httpstream`, `.../spdy` for multiplexed stream transport.
  - `k8s.io/streaming/pkg/runtime` (`utilruntime.HandleError`) for error reporting.
  - `k8s.io/klog/v2` for verbose trace logging.
- **Integration role**: Core server-side stream lifecycle manager for non-WebSocket port-forward requests in CRI streaming.
- **Risks**:
  - Old-client `requestID` fallback is best-effort and can mis-pair streams under concurrent creation.
  - Goroutine-per-complete-pair and per-new-pair monitor can scale poorly under high churn.
  - `removeStreamPair` assumes map entry exists when removing streams; misuse could panic if path changes.
- **Study notes**: Focus on pairing/timeout mechanics and backward-compat path; those are most correctness-sensitive.

### `portforward.go`
- **Purpose**: Defines the forwarding abstraction (`PortForwarder`) and top-level transport dispatch (`ServePortForward`).
- **Important symbols/config**:
  - `PortForwarder` interface: `PortForward(ctx, name, uid, port, stream) error`.
  - `ServePortForward(...)`: routes to WebSocket (`handleWebSocketStreams`) or SPDY/httpstream (`handleHTTPStreams`) based on `wsstream.IsWebSocketRequest`.
- **Dependencies**:
  - `k8s.io/streaming/pkg/httpstream/wsstream` for request-type detection.
  - `k8s.io/streaming/pkg/runtime` for error handling.
- **Integration role**: Entry point called by higher CRI streaming server layers; decouples protocol framing from backend pod-port I/O implementation.
- **Risks**:
  - Error handling is fire-and-log (`runtime.HandleError`) with no explicit response shaping here; behavior depends on inner handlers.
  - `supportedProtocols` behavior differs by transport path (WebSocket path currently does not consume it in this code).
- **Study notes**: Interface boundary is the key seam for runtime-specific forwarding logic and testing/mocking.

### `websocket.go`
- **Purpose**: Implements WebSocket-based port-forwarding (v4 channel protocol), including option parsing, channel setup, and per-port forwarding.
- **Important symbols/config**:
  - Channel constants: `dataChannel`, `errorChannel`.
  - Protocol names: `v4BinaryWebsocketProtocol`, `v4Base64WebsocketProtocol`.
  - `V4Options{Ports []int32}`: transport request contract for requested ports.
  - `NewV4Options(req)`: parses `?port=` query values (supports comma-separated entries), validates positive 16-bit range.
  - `handleWebSocketStreams(...)`: creates 2 channels per port (data/error), opens wsstream connection, writes 2-byte little-endian port prefix to both streams, runs forwarding handler.
  - `websocketStreamHandler.run()`: concurrent `PortForward` execution per requested port with `sync.WaitGroup`.
- **Dependencies**:
  - `k8s.io/streaming/pkg/httpstream/wsstream` for channelized WS transport.
  - `k8s.io/cri-streaming/pkg/streaming/internal/httpresponse` for original response writer handling.
  - `k8s.io/streaming/pkg/runtime` and `k8s.io/klog/v2` for error/logging.
- **Integration role**: Alternate transport path for clients using channel WebSockets instead of SPDY streams; supports multi-port forwarding in one connection.
- **Risks**:
  - `supportedPortForwardProtocols` and `streamCreationTimeout` are accepted by signature but unused in implementation.
  - Writes of initial port bytes ignore returned errors.
  - Concurrent per-port forwarding can increase resource pressure with large port lists.
- **Study notes**: Distinguish this model from HTTP stream pairing: WS pre-allocates channels per port and avoids requestID-based pairing logic.


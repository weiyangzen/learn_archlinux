# Research: sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/wsstream/stream.go

Source group: `group-029413-c2791faf537a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/wsstream/conn.go`

- Purpose: Implements multiplexed bidirectional streaming over a single WebSocket, where each frame is tagged with a channel id (stdin/stdout/stderr style usage).
- Important symbols/config:
  - `ChannelWebSocketProtocol` (`channel.k8s.io`) and `Base64ChannelWebSocketProtocol` (`base64.channel.k8s.io`) define wire formats.
  - `streamCloseSignal` (`255`) plus `protocolSupportsStreamClose()` enables half-close behavior for `v5.channel.k8s.io`.
  - `ChannelType` (`ReadChannel`, `WriteChannel`, `ReadWriteChannel`, `IgnoreChannel`) controls per-channel duplex mode.
  - `Conn` owns negotiated protocol, codec selection (`rawCodec`/`base64Codec`), channel objects, timeout, and lifecycle.
  - `NewDefaultChannelProtocols()` registers default subprotocol map including empty protocol fallback.
- Dependencies:
  - `golang.org/x/net/websocket` for handshake/ServeHTTP/message send/receive.
  - `k8s.io/streaming/pkg/httpstream` for upgrade detection.
  - `k8s.io/streaming/pkg/runtime` and `k8s.io/klog/v2` for crash safety and logging.
  - `encoding/base64`, `io`, `net/http`, `time`, `strings`.
- Integration role:
  - Server-side entrypoint is `Conn.Open()`, which starts websocket server handler, waits for `initialize()`, then returns `[]io.ReadWriteCloser` channels to higher-level remotecommand logic.
  - `handle()` demuxes incoming frames to per-channel pipes; `write()` muxes outgoing channel payloads.
  - Protocol feature detection helpers (`IsWebSocketRequest*`) are used by HTTP handlers before upgrading.
- Risks/edge cases:
  - Base64 protocol channel index is ASCII `'0'+num`; only single-digit channel IDs are representable in this encoding path.
  - `Open()` uses goroutine + panic channel; correctness depends on `ready` close ordering and no double-close races.
  - Invalid close frames in v5 (`len!=2` or bad channel) terminate handler loop.
  - `websocketChannel.Close()` only closes pipe writer; consumers must handle EOF and connection teardown properly.
- Study notes:
  - Read this together with Kubernetes remotecommand protocol versions; v5 adds semantic half-close not full socket close.
  - Timeout model is idle-deadline refresh per send/receive, not absolute session TTL.
  - `IgnoreChannel` silently discards read/write attempts, useful for reserved channels.

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/wsstream/doc.go`

- Purpose: Package-level protocol documentation for `wsstream`, especially Kubernetes remotecommand websocket subprotocol evolution.
- Important symbols/config:
  - Documents `channel.k8s.io` framing (1-byte channel prefix).
  - Tracks version semantics: `v2` versioned baseline, `v3` resize channel, `v4` structured error channel, `v5` CLOSE signal (`255, <channel>`).
- Dependencies: No runtime dependencies; this is narrative/spec context for maintainers and integrators.
- Integration role:
  - Serves as authoritative in-package contract for clients/servers implementing these protocols.
  - Clarifies channel conventions aligned with POSIX fd mapping.
- Risks/edge cases:
  - Comments are normative guidance; drift between docs and code would cause interop bugs.
  - Version-specific behaviors (especially v5 close signaling) must match both client and server handling.
- Study notes:
  - Use this file to understand intended semantics before reading `conn.go` and higher-level exec/attach implementations.

### `sources/virtualization-containers/containerd/vendor/k8s.io/streaming/pkg/httpstream/wsstream/stream.go`

- Purpose: Implements one-way websocket streaming (`Reader`) from an `io.Reader` to client, with optional ping and optional base64 output encoding.
- Important symbols/config:
  - Subprotocols: `binary.k8s.io` (raw bytes) and `base64.binary.k8s.io` (text-safe payloads), plus empty fallback.
  - `Reader` fields: protocol map, selected protocol, timeout, ping flag, error channel, contextual logger.
  - `Copy()` starts websocket server and blocks on `r.err` for completion/failure.
  - `messageCopy()` is the core loop (read source -> websocket send), including zero-length ping bootstrap.
- Dependencies:
  - `golang.org/x/net/websocket`, `encoding/base64`, `io`, `net/http`, `sync`, `time`.
  - Shared package helpers: `handshake()` and `IgnoreReceivesWithLogger()` from `conn.go`.
  - `k8s.io/streaming/pkg/runtime` and `k8s.io/klog/v2`.
- Integration role:
  - Used for streaming-only endpoints where client input is ignored but connection closure from either side should terminate cleanly.
  - The side goroutine calling `IgnoreReceivesWithLogger` detects client close and triggers `closeConn()`.
- Risks/edge cases:
  - `Copy()` launches ServeHTTP asynchronously and relies on `r.err`; handler never reached means caller waits indefinitely unless ServeHTTP fails path still signals.
  - Base64 mode increases payload size and alloc/cpu cost.
  - Ping behavior differs by protocol type (`""` vs `[]byte{}`), which clients must tolerate.
- Study notes:
  - Compare with `Conn` when deciding between full duplex multiplexing and single stream push.
  - `sync.Once` around connection close prevents double-close races between sender completion and client-disconnect watcher.


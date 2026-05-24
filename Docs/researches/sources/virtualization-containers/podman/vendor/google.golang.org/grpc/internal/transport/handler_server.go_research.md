# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/handler_server.go

Source group: `group-035976-5f2dce973805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/bdp_estimator.go`
- **Purpose:** Adaptive BDP (bandwidth-delay product) estimator that grows HTTP/2 flow-control windows based on observed data/RTT.
- **Important symbols/config:** `bdpLimit` (16 MiB cap), smoothing/tuning constants `alpha`, `beta`, `gamma`, special `bdpPing`, state in `bdpEstimator` (`bdp`, `sample`, `bwMax`, `rtt`, `isSent`).
- **Dependencies:** `sync`, `time`; callback `updateFlowControl(uint32)` into transport (`http2Client`/`http2Server`).
- **Integration role:** `add()` is fed by incoming DATA; `timesnap()` is called when ping is written; `calculate()` runs on ping ACK and may trigger connection + stream window resize.
- **Risks:** Heuristic tuning is sensitive; `bwCurrent == b.bwMax` uses float equality; stale/zero `sentAt` would distort RTT if ping bookkeeping breaks.
- **Study notes:** Core of dynamic window sizing; read together with `handleData()` and `updateFlowControl()` in client/server transports.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/client_stream.go`
- **Purpose:** Client-side stream object exposing read/write/header/status behavior over shared transport.
- **Important symbols/config:** `ClientStream` fields `done`, `headerChan`, `headerValid`, `noHeaders`, `status`, atomics `bytesReceived` and `unprocessed`.
- **Dependencies:** `http2`, `mem`, `metadata`, `stats`, `status`; delegates work to `http2Client`.
- **Integration role:** Thin API layer: `Read()` increments recv metrics, `Write()` calls transport writer, `Close()` maps to `closeStream`, `waitOnHeader()` synchronizes metadata/status visibility.
- **Risks:** Header/status consumers must wait on `headerChan`/`done`; races avoided via atomics and channel-close CAS, but misuse by callers can still read pre-final state.
- **Study notes:** Acts as per-RPC state container while flow control and frame I/O stay in transport/loopy.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/controlbuf.go`
- **Purpose:** Central control-plane queue and loopy writer implementation for outbound HTTP/2/control frame scheduling.
- **Important symbols/config:** `controlBuffer`, `cbItem` types (`headerFrame`, `dataFrame`, `cleanupStream`, `ping`, etc.), `maxQueuedTransportResponseFrames`, `loopyWriter`, per-stream `outStream` queues.
- **Dependencies:** `http2`, `hpack`, `mem`, `grpclog`, `net`, `sync/atomic`, runtime scheduling (`Gosched`).
- **Integration role:** Bridges high-level transport events to wire writes; enforces fairness (round-robin active streams), flow-control quotas, header encoding, GOAWAY/cleanup sequencing.
- **Risks:** Concurrency-sensitive queue/close paths; incorrect cleanup leaks buffers; throttling threshold impacts backpressure/latency; loopy exit semantics affect graceful drain behavior.
- **Study notes:** This is the transport “scheduler core”; understand `run()`, `handle()`, and `processData()` first.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/defaults.go`
- **Purpose:** Shared transport defaults for windows, keepalive, stream limits, quotas, and header limits.
- **Important symbols/config:** `defaultWindowSize`, `initialWindowSize`, keepalive defaults, `defaultWriteQuota`, header list defaults, `upcomingDefaultHeaderListSize`, `MaxStreamID`.
- **Dependencies:** `math`, `time`.
- **Integration role:** Baseline values consumed by client/server constructors and flow-control logic.
- **Risks:** Constant changes shift wire behavior and compatibility/perf; `MaxStreamID` is mutable for tests, so production code should assume possible override.
- **Study notes:** Good reference for “why this limit exists” when debugging transport behavior.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/flowcontrol.go`
- **Purpose:** Implements outbound write quota and inbound connection/stream flow-control accounting.
- **Important symbols/config:** `writeQuota`, `trInFlow` (transport-level inbound FC), `inFlow` (stream-level inbound FC), `maxWindowSize` interactions.
- **Dependencies:** `sync`, `sync/atomic`, `math`, `fmt`.
- **Integration role:** Used by client/server stream reads/writes and window update emission (`adjustWindow`, `updateWindow`).
- **Risks:** Incorrect pending counters lead to protocol errors or stalls; intentional context/error behavior in quota waits can delay cancellation visibility.
- **Study notes:** `maybeAdjust()`/`onRead()` explain how large reads can temporarily grow windows beyond base limit.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/handler_server.go`
- **Purpose:** Alternative server transport for `grpc.Server.ServeHTTP` using Go `net/http` HTTP/2 handler path (single request/stream).
- **Important symbols/config:** `NewServerHandlerTransport`, `serverHandlerTransport`, serialized `writes` channel, `mapRecvMsgError`.
- **Dependencies:** `net/http`, `http2`, `metadata`, `status/codes`, `stats`, `peer`, `credentials`, `mem`.
- **Integration role:** Adapts HTTP request/response semantics into `ServerTransport`/`ServerStream` API without low-level frame management.
- **Risks:** Single-stream model differs from native multi-stream transport; `Drain()` unimplemented (panic); correctness depends on serialized write goroutine discipline.
- **Study notes:** Useful contrast with `http2_server.go`; simpler path, fewer flow-control responsibilities.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/http2_client.go`
- **Purpose:** Full HTTP/2 client transport lifecycle: dial/handshake, stream creation, frame reader/writer loops, flow control, keepalive, GOAWAY handling.
- **Important symbols/config:** `http2Client` state (`activeStreams`, `streamQuota`, `state`, `goAway*`), `NewHTTP2Client`, `NewStream`, `closeStream`, `reader`, `keepalive`.
- **Dependencies:** HTTP/2/HPACK, credentials/auth, resolver/proxy attributes, channelz/stats, internal grpc packages, keepalive, mem.
- **Integration role:** Main client-side transport implementation consumed by higher gRPC client layers.
- **Risks:** High concurrency complexity (`mu` + control buffer + goroutines); stream quota/state transitions are subtle; GOAWAY multi-frame logic and context-cancel races are critical paths.
- **Study notes:** Follow data path: `NewStream` -> `controlBuf`/`loopy` write -> `reader` frame dispatch -> `ClientStream` recv buffer.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/http2_server.go`
- **Purpose:** Full HTTP/2 server transport lifecycle: preface/settings, stream admission, frame processing, write path, keepalive enforcement, draining.
- **Important symbols/config:** `http2Server`, `NewServerTransport`, `operateHeaders`, `writeHeader`/`writeStatus`, `Drain`, ping-strike policy.
- **Dependencies:** HTTP/2/HPACK, channelz/stats, keepalive, tap, status/codes, mem, internal helpers.
- **Integration role:** Primary server-side transport under standard gRPC server (non-ServeHTTP path).
- **Risks:** Admission/validation path is protocol-sensitive; max-stream and drain sequencing (`maxStreamMu` + `mu`) is deadlock-prone if altered; keepalive strikes can terminate noisy clients.
- **Study notes:** Read with `controlbuf.go` to understand how stream lifecycle and wire writes are decoupled.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/http_util.go`
- **Purpose:** Shared HTTP/2 transport utilities: header classification/encoding, timeout parsing, frame read/write wrapper, dial-target parsing.
- **Important symbols/config:** `http2ErrConvTab`, `HTTPStatusConvTab`, metadata encode/decode helpers, `decodeTimeout`, `framer`, `bufWriter`, `http2MaxFrameLen`.
- **Dependencies:** `http2`, `hpack`, base64/UTF-8 utilities, buffer pooling (`mem`, internal pools), env config for reader pooling.
- **Integration role:** Used by both client/server transports for wire framing, metadata normalization, and error/status translation.
- **Risks:** Encoding/decoding bugs surface as protocol errors; pooled buffer lifetime handling must stay correct to avoid leaks/corruption; frame parsing errors influence connection teardown.
- **Study notes:** `framer.readDataFrame()` is key for copy-avoidance and pooled memory behavior.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/logging.go`
- **Purpose:** Transport-scoped logger setup with per-transport pointer prefixes.
- **Important symbols/config:** package `logger`, `prefixLoggerForServerTransport`, `prefixLoggerForServerHandlerTransport`, `prefixLoggerForClientTransport`.
- **Dependencies:** public/internal gRPC logging packages.
- **Integration role:** Standardized debug/error context for concurrent transport instances.
- **Risks:** Minimal; mostly observability plumbing.
- **Study notes:** Prefix format helps correlate logs with specific transport object lifetimes.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/proxy.go`
- **Purpose:** HTTP CONNECT proxy tunnel setup for transport dialing.
- **Important symbols/config:** `proxyDial`, `doHTTPConnectHandshake`, `Proxy-Authorization`, `bufConn`.
- **Dependencies:** `net/http`, `httputil`, `proxyattributes`, resolver/internal dialer.
- **Integration role:** Invoked from client dial path when proxy attributes are present.
- **Risks:** CONNECT failures surface as dial errors; response dump can include proxy response content; buffered extra bytes must be preserved (`bufConn`) to avoid protocol breakage.
- **Study notes:** Small but critical path for enterprise/proxied deployments.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/server_stream.go`
- **Purpose:** Server-side stream API wrapper over common `Stream` for headers/trailers/compression/status writes.
- **Important symbols/config:** `ServerStream` fields (`header`, `headerSent`, `clientAdvertisedCompressors`), `SendHeader`, `Write`, `WriteStatus`, `SetHeader`, `SetTrailer`.
- **Dependencies:** `metadata`, `status`, `mem`, context/sync/atomic.
- **Integration role:** Per-RPC server stream object used by RPC handlers; delegates actual I/O to `internalServerTransport`.
- **Risks:** Header/trailer mutation after send/stream end returns errors; callers must avoid parallel unsafe metadata writes.
- **Study notes:** Pairs with `server transport` implementations; this layer mostly enforces API/state semantics.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/transport.go`
- **Purpose:** Core abstractions and shared machinery for transport package: stream buffers, reader pipeline, interfaces, configs, common errors/types.
- **Important symbols/config:** `recvBuffer`, `recvBufferReader`, `Stream` + state machine, `transportReader`, `ClientTransport`/`ServerTransport` interfaces, `ConnectOptions`, `ServerConfig`, `CallHdr`, `ConnectionError`, `GoAwayInfo`.
- **Dependencies:** context, io/net/time, HTTP/2, credentials, keepalive, stats/channelz, mem/metadata/status.
- **Integration role:** Foundational contract layer used by all concrete transport implementations.
- **Risks:** Subtle cancellation ordering (notably client recv path delaying ctx error to preserve trailer race behavior); misuse of stream state transitions can cause stuck or double-close behavior.
- **Study notes:** Best entry point for conceptual model; then branch to `http2_client.go`, `http2_server.go`, and `controlbuf.go` for concrete behavior.


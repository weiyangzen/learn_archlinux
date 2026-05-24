# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/handler_server.go

Source group: `group-029244-3126eeeac699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/bdp_estimator.go`
- Purpose: Adaptive bandwidth-delay product (BDP) estimation to grow HTTP/2 flow-control windows beyond defaults when network can sustain more in-flight data.
- Important symbols/configuration: `bdpLimit` (16MB cap), smoothing/tuning constants `alpha`, `beta`, `gamma`, sentinel `bdpPing`, and `bdpEstimator` fields (`bdp`, `sample`, `bwMax`, `rtt`, `sampleCount`).
- Dependencies: `time`, `sync`, and callback `updateFlowControl(uint32)` implemented by client/server transports.
- Integration role: `add()` is called on inbound DATA accounting; `timesnap()` on ping send; `calculate()` on ping ACK; if thresholds pass, transport updates connection and stream windows.
- Risks: Aggressive `gamma=2` growth can overshoot; RTT smoothing comment/implementation mismatch could be misread; correctness depends on ping ACK matching sentinel payload and lock discipline.
- Study notes: Trace end-to-end with `http2_client.go`/`http2_server.go` `handleData()` and `handlePing()` to understand when estimates trigger SETTINGS + WINDOW_UPDATE.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/client_stream.go`
- Purpose: Client-side stream wrapper over shared `Stream` state, exposing read/write/header/trailer/status behaviors.
- Important symbols/configuration: `ClientStream` fields `headerChan`, `done`, `status`, `headerValid`, `noHeaders`, atomics `bytesReceived` and `unprocessed`; methods `waitOnHeader()`, `Header()`, `TrailersOnly()`, `Close()`.
- Dependencies: `http2Client`, `metadata`, `status`, `stats`, `mem`, `http2`.
- Integration role: Delegates I/O and flow-control updates to `http2Client` (`write`, `closeStream`, `adjustWindow`, `updateWindow`); acts as synchronization point for header/trailer visibility.
- Risks: Header channel close ordering is subtle; context cancellation races are handled by forced `Close(ContextErr(...))`, but misuse can still produce surprising error timing.
- Study notes: Pair with `transport.recvBufferReader` and `http2Client.operateHeaders/closeStream` for lifecycle correctness.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/controlbuf.go`
- Purpose: Central control-plane queue and loopy writer scheduler for outbound HTTP/2/control actions (headers, data scheduling, settings, ping, goaway, window updates, cleanup).
- Important symbols/configuration: `controlBuffer` (`put/get/executeAndPut/finish/throttle`), `cbItem` variants, `maxQueuedTransportResponseFrames` throttling, `loopyWriter.run()` and `processData()` round-robin active stream scheduling.
- Dependencies: `http2`, `hpack`, `mem`, `net`, `sync/atomic`, logging, `bdpEstimator`.
- Integration role: All client/server transport operations enqueue control items; loopy serializes protocol writes, enforces flow-control quotas, stream state transitions, and graceful drain semantics.
- Risks: Concurrency complexity (control buffer locks + transport locks) can deadlock if violated; memory safety depends on correct `mem.BufferSlice.Free()` paths during cleanup; throttle channel lifecycle must match frame counters exactly.
- Study notes: This is the key execution core. Read `handle()` dispatch table, then `processData()` and cleanup paths for backpressure and leak behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/defaults.go`
- Purpose: Defines transport-level default constants for windows, keepalive, stream limits, header-list limits, and write quota.
- Important symbols/configuration: `defaultWindowSize`, `initialWindowSize`, keepalive defaults, `maxWindowSize`, `defaultWriteQuota`, header list defaults including `upcomingDefaultHeaderListSize`, and mutable `MaxStreamID`.
- Dependencies: `math`, `time`.
- Integration role: Shared baseline consumed by client/server constructors, flow-control logic, and stream-ID rollover/drain behavior.
- Risks: Changing defaults has broad behavioral impact (memory, latency, compatibility); `MaxStreamID` is mutable for tests and can alter production behavior if modified improperly.
- Study notes: Keep this file in mind when analyzing observed runtime behavior before assuming dynamic logic is at fault.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/flowcontrol.go`
- Purpose: Implements stream write quotas and inbound flow-control accounting for both transport and per-stream windows.
- Important symbols/configuration: `writeQuota.get/replenish`, `trInFlow` (connection read-side with quarter-window ACK threshold), `inFlow` (`pendingData`, `pendingUpdate`, `delta`, `maybeAdjust`, `onData`, `onRead`).
- Dependencies: `sync`, `sync/atomic`, `math`, `fmt`.
- Integration role: Used by `Stream` reads/writes and by client/server frame handlers to trigger WINDOW_UPDATE at thresholded intervals and enforce flow-control violations.
- Risks: Off-by-one/overflow around `maxWindowSize`; `writeQuota.get` can block until done/ch signal; incorrect `delta` handling could under/over-update peer windows.
- Study notes: Understand two distinct layers: write scheduling quota (`writeQuota`) vs HTTP/2 inbound window bookkeeping (`inFlow`/`trInFlow`).

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/handler_server.go`
- Purpose: Alternate server transport implementing gRPC over `net/http` `ServeHTTP` path (single RPC per HTTP request) instead of raw frame server.
- Important symbols/configuration: `NewServerHandlerTransport`, `serverHandlerTransport`, serialized `writes` channel, `writeHeader/write/writeStatus`, timeout decode via `grpc-timeout`, `mapRecvMsgError`.
- Dependencies: `net/http`, `http2`, `metadata`, `status/codes`, `stats`, `credentials`, protobuf status details marshaling.
- Integration role: Used for `grpc.Server.ServeHTTP`; bridges HTTP handler semantics to internal `ServerStream` APIs.
- Risks: Single-stream model differs from multiplexed transport; write serialization correctness relies on `runStream`; metadata/header filtering mistakes can expose malformed headers.
- Study notes: Compare behavior with `http2_server.go` for feature differences (no loopy/controlbuf scheduling, no explicit window management hooks).

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/http2_client.go`
- Purpose: Full client-side HTTP/2 transport implementation (dial, handshake, stream creation, frame read loop, flow control, keepalive, GOAWAY/drain, stats/channelz).
- Important symbols/configuration: `http2Client` fields (`controlBuf`, `fc`, `activeStreams`, `streamQuota`, `bdpEst`, keepalive state), `NewHTTP2Client`, `NewStream`, `closeStream`, `handle*` frame methods, `updateFlowControl`.
- Dependencies: broad grpc internals (`credentials`, `channelz`, `stats`, resolver/proxy attrs, keepalive), `http2/hpack`, network/socket helpers.
- Integration role: Core implementation behind client transport interface; coordinates reader goroutine + loopy writer via `controlBuf`.
- Risks: High concurrency surface (`mu` + control buffer locks + goroutines); stream quota and GOAWAY handling are nuanced; errors during auth metadata/header generation affect retry semantics (`NewStreamError.AllowTransparentRetry`).
- Study notes: Best reading order: constructor, `NewStream`, reader `switch` (`operateHeaders`, `handleData`, `handleGoAway`), then shutdown (`GracefulClose`, `Close`, keepalive).

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/http2_server.go`
- Purpose: Raw-frame HTTP/2 server transport implementation (preface/settings, stream lifecycle, flow control, keepalive enforcement, draining, GOAWAY sequencing).
- Important symbols/configuration: `http2Server` state (`activeStreams`, `controlBuf`, `fc`, keepalive policy/strikes, `maxStreamID`), `NewServerTransport`, `operateHeaders`, `writeHeader/writeStatus/writeEarlyAbort`, `Drain`, `outgoingGoAwayHandler`.
- Dependencies: `http2/hpack`, grpc internals (channelz, keepalive, status/pretty, tap, metadata), `proto`.
- Integration role: Primary server transport for grpc-go listener-based server; hands `ServerStream` to upper RPC handler while managing wire protocol and connection policy.
- Risks: Protocol enforcement paths are complex (authority/host rules, method checks, malformed metadata); keepalive strike policy can disconnect noisy clients; shutdown/drain ordering must avoid leaking streams.
- Study notes: Focus on `operateHeaders` validation branches and `finishStream/closeStream` distinction (state cleanup vs queued trailer write).

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/http_util.go`
- Purpose: Shared HTTP/2 transport utilities: header classification/encoding, grpc-timeout/message encoding, framing helpers, buffered I/O pools, frame parsing.
- Important symbols/configuration: `http2ErrConvTab`, `HTTPStatusConvTab`, `isReservedHeader`/`isWhitelistedHeader`, `encode/decodeMetadataHeader`, `decodeTimeout`, `framer`/`bufWriter`, `parsedDataFrame`, `ParseDialTarget`.
- Dependencies: `http2/hpack`, `mem`, internal buffer pool and ready-reader utilities, `envconfig`.
- Integration role: Foundation used by both client and server transports for wire framing and protocol value transformations.
- Risks: Encoding/decoding bugs can break interoperability/security boundaries; pooled buffer ownership in `readDataFrame` must be exact to avoid leaks/corruption.
- Study notes: `framer.readFrame()` special-cases DATA to reduce copies; this optimization path is important for perf and correctness.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/logging.go`
- Purpose: Transport-scoped logger setup with per-transport prefix helpers.
- Important symbols/configuration: global `logger = grpclog.Component("transport")`; `prefixLoggerForServerTransport`, `prefixLoggerForServerHandlerTransport`, `prefixLoggerForClientTransport`.
- Dependencies: grpc logging packages.
- Integration role: Provides consistent contextual logging across client/server/handler transports.
- Risks: Minimal functional risk; pointer-based prefixes are process-local diagnostics only.
- Study notes: Useful when tracing concurrent transports in logs.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/proxy.go`
- Purpose: HTTP CONNECT proxy dialing and handshake support for client transport.
- Important symbols/configuration: `proxyDial`, `doHTTPConnectHandshake`, `proxyAuthHeaderKey`, `bufConn` (preserves buffered bytes after `ReadResponse`), `basicAuth`.
- Dependencies: `net/http`, `httputil`, `proxyattributes`, resolver/internal net dialer.
- Integration role: Invoked from client `dial()` when resolver address includes proxy options.
- Risks: Sensitive auth header construction; handshake failure dumps full response (may include proxy details); buffered-byte wrapping is subtle but necessary to avoid data loss.
- Study notes: `bufConn` is key detail: prevents losing bytes already read past CONNECT response boundary.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/server_stream.go`
- Purpose: Server-side stream facade over shared `Stream`, exposing header/trailer/compression/status APIs for RPC handlers.
- Important symbols/configuration: `ServerStream` fields (`header`, `trailer` via embedded stream, `headerSent` atomic, `hdrMu`, `cancel`, advertised compressor string), methods `SetHeader`, `SetTrailer`, `SendHeader`, `WriteStatus`.
- Dependencies: `internalServerTransport`, `metadata`, `status`, `mem`.
- Integration role: Upper-layer server handlers interact with this type; transport implementations (`http2_server`, `handler_server`) provide actual write/read behavior.
- Risks: API docs warn against parallel header/trailer mutations with writes; header-sent and stream-state checks enforce sequencing but misuse can still race at app layer.
- Study notes: Header/trailer state is mostly local; actual wire timing controlled by underlying transport (`writeHeaderLocked`/`writeStatus`).

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/transport.go`
- Purpose: Core abstractions and shared stream/transport machinery: interfaces, stream state machine, recv buffering, read paths, common errors/config types.
- Important symbols/configuration: `recvBuffer`/`recvBufferReader`, `Stream` (`read`, `ReadMessageHeader`, state atomics), interfaces (`ClientTransport`, `ServerTransport`, `internalServerTransport`), config structs (`ServerConfig`, `ConnectOptions`, `CallHdr`), errors (`ErrConnClosing`, `errStreamDrain`), `GoAwayInfo`.
- Dependencies: context/net/http2/status/metadata/credentials/channelz/keepalive/mem.
- Integration role: Contract layer binding client/server implementations; shared flow-control read integration via `transportReader` and `windowHandler`.
- Risks: Subtle cancellation behavior in client recv path intentionally delays ctx errors to avoid trailer races; misuse of state transitions can cause duplicate close/write behaviors.
- Study notes: This is the semantic backbone. Read this first when mapping behavior across `http2_client.go` and `http2_server.go`.


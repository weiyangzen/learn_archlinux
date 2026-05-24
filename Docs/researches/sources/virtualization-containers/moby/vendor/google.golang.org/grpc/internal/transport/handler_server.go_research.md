# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/handler_server.go

Source group: `group-034461-687fab020b06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/bdp_estimator.go`
- **Purpose:** Adaptive bandwidth-delay product (BDP) estimator used to grow HTTP/2 flow-control windows dynamically.
- **Important symbols/config:** `bdpLimit` (16MiB cap), `alpha` (RTT smoothing), `beta` (sample threshold), `gamma` (growth factor), sentinel `bdpPing`, `updateFlowControl` callback.
- **Dependencies:** `ping` type from control path; `time`, `sync`; invoked by client/server `handleData`, `handlePing`, and loopy ping write path.
- **Integration role:** Counts bytes between BDP ping send/ack cycles and triggers connection+stream window growth through `updateFlowControl`.
- **Risks:** RTT sampling depends on `timesnap` being called for matching ping; missed/late timestamp can skew `bwCurrent`. Growth is conservative but can still overshoot until capped. Locking is correct but callback executes unlocked (good for avoiding deadlock).
- **Study notes:** Track full cycle across `http2_{client,server}.go` (`add` -> send `bdpPing` -> `timesnap` -> `calculate` -> `updateFlowControl`).

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/client_stream.go`
- **Purpose:** Client-side stream façade over shared `Stream` core plus client-transport-specific lifecycle/state.
- **Important symbols/config:** `headerChan`/`headerChanClosed`, `headerValid`, `noHeaders`, `status`, `bytesReceived`, `unprocessed`, `done`.
- **Dependencies:** `http2Client` methods (`write`, `closeStream`, `adjustWindow`, `updateWindow`), metadata/status/stats packages.
- **Integration role:** Exposes RPC-facing operations (`Read`, `Write`, `Header`, `Status`, `Done`) and synchronizes header visibility with cancellation handling.
- **Risks:** `Header()` and `RecvCompress()` block on `waitOnHeader`; cancellation path forcibly closes stream, so callers must tolerate context-derived terminal errors.
- **Study notes:** Compare with `ServerStream` for symmetry and differences (client has header wait channel and unprocessed-stream signaling).

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/controlbuf.go`
- **Purpose:** Central serialized control-plane queue between transport reader/stream goroutines and loopy writer.
- **Important symbols/config:** `cbItem` variants (`headerFrame`, `dataFrame`, `cleanupStream`, `goAway`, `ping`, etc.), `controlBuffer` with `executeAndPut/get/finish`, `maxQueuedTransportResponseFrames` throttling, `loopyWriter`.
- **Dependencies:** `http2`, `hpack`, `mem`, `grpclog`, `net`, `runtime`; used by both client/server transports.
- **Integration role:** Converts concurrent events into ordered actions, enforces backpressure for peer-triggered response frames, drives frame writes and stream scheduling (`activeStreams` round-robin).
- **Risks:** Complex concurrency boundaries (`controlBuffer.mu` vs transport locks) can deadlock if violated; cleanup paths must free `mem.BufferSlice` exactly once; draining/goaway behavior depends on correct state transitions.
- **Study notes:** This is the core execution engine; read `loopyWriter.run()`, then `handle()` dispatch, then `processData()` flow-control scheduling.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/defaults.go`
- **Purpose:** Transport-wide defaults for windows, keepalive, stream limits, and header list sizing.
- **Important symbols/config:** `defaultWindowSize`, `initialWindowSize`, keepalive defaults, `defaultWriteQuota`, `maxWindowSize`, `MaxStreamID` (75% of max int32 stream ID space).
- **Dependencies:** `math`, `time`.
- **Integration role:** Shared baseline across client/server setup and flow-control math.
- **Risks:** Changing defaults shifts performance and compatibility characteristics globally (e.g., keepalive aggressiveness, header limits).
- **Study notes:** `upcomingDefaultHeaderListSize` is used for warning logs when large headers exceed future expected default.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/flowcontrol.go`
- **Purpose:** Implements per-stream write quota and inbound flow-control accounting for transport and stream levels.
- **Important symbols/config:** `writeQuota` (`get`, `replenish`), `trInFlow` (connection-level inbound update threshold), `inFlow` (`maybeAdjust`, `onData`, `onRead`, `delta` oversize-read compensation).
- **Dependencies:** `sync`, `sync/atomic`, `math`, `fmt`; constants from `defaults.go`.
- **Integration role:** Governs sender pacing and receiver window update emission used by `http2_client/server` and loopy.
- **Risks:** Oversubscription/under-update bugs here can cause stalls or flow-control violations; `maybeAdjust` relies on read-intent size assumptions.
- **Study notes:** Follow interaction chain: app read intent -> `maybeAdjust`; incoming data -> `onData`; bytes consumed -> `onRead` window updates.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/handler_server.go`
- **Purpose:** Alternate server transport for `grpc.Server.ServeHTTP` using net/http’s HTTP/2 handling instead of low-level frame loop.
- **Important symbols/config:** `NewServerHandlerTransport`, `serverHandlerTransport`, serialized `writes` channel, `writeHeader/write/writeStatus`, `mapRecvMsgError`.
- **Dependencies:** `net/http`, `http2`, metadata/status/stats/peer/credentials/proto.
- **Integration role:** Bridges unary/stream RPC serving onto an HTTP handler request lifecycle (one HTTP request == one gRPC stream).
- **Risks:** Different behavior surface from raw `http2Server` (no transport-level window management, single-stream scope); correctness depends on strict write serialization and timely close.
- **Study notes:** Compare to `http2_server.go` to understand which transport features are intentionally absent/simplified.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/http2_client.go`
- **Purpose:** Full client-side HTTP/2 transport: dial, TLS/auth, stream creation, frame reader/writer coordination, keepalive, GOAWAY/drain.
- **Important symbols/config:** `http2Client` state fields, `NewHTTP2Client`, `NewStream`, `closeStream`, `handle*` frame handlers, `keepalive`, `updateFlowControl`, `streamsQuotaAvailable`.
- **Dependencies:** HTTP/2 + HPACK, credentials stack, resolver/proxy attrs, channelz, stats, mem pool, transport utilities.
- **Integration role:** Main client transport implementation behind gRPC channels; couples stream lifecycle with shared connection flow-control and protocol handling.
- **Risks:** High concurrency complexity (`mu`, `controlBuf`, stream states, header channel closure); GOAWAY multi-frame semantics and quota wakeups are subtle; improper ordering could leak streams or misreport retryability.
- **Study notes:** Best reading order: `NewHTTP2Client` -> `reader` loop (`handle*`) -> `NewStream` admission -> `closeStream` teardown -> keepalive/drain.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/http2_server.go`
- **Purpose:** Full server-side HTTP/2 transport: handshake, stream admission, header parsing/validation, data handling, keepalive policy, draining.
- **Important symbols/config:** `http2Server`, `NewServerTransport`, `operateHeaders`, `HandleStreams`, `writeHeader/writeStatus/writeEarlyAbort`, `Drain`/`outgoingGoAwayHandler`.
- **Dependencies:** HTTP/2 + HPACK, keepalive policy, tap/stats/channelz, mem pool, proto/status utilities.
- **Integration role:** Core server transport used by grpc server for multiplexed streams and protocol enforcement.
- **Risks:** Header validation and protocol error paths are security-critical; draining/goaway two-phase logic is subtle; stream deletion must stay synchronized with loopy cleanup to avoid leaks/races.
- **Study notes:** Focus on admission path (`operateHeaders`) and termination path (`finishStream`/`closeStream`), then keepalive enforcement (`pingStrikes`).

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/http_util.go`
- **Purpose:** Shared HTTP/2 transport utilities: header classification/encoding, timeout and grpc-message encoding, framer/buffered writer, dial target parsing.
- **Important symbols/config:** `http2ErrConvTab`, `HTTPStatusConvTab`, `encode/decodeMetadataHeader`, `decodeTimeout`, `bufWriter`, `framer.readFrame/readDataFrame`, `http2MaxFrameLen`.
- **Dependencies:** `http2`, `hpack`, `mem`, base64/url/strconv/time utilities.
- **Integration role:** Foundational helper layer used by client/server transports and framing code.
- **Risks:** Framing and decode helpers are correctness-critical; mistakes can corrupt metadata, misclassify errors, or violate HTTP/2 framing rules.
- **Study notes:** `framer` optimization path avoids DATA-frame copies and uses buffer pooling; this impacts memory profile under load.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/logging.go`
- **Purpose:** Defines transport component logger and per-transport prefix-loggers.
- **Important symbols/config:** package logger (`grpclog.Component("transport")`), `prefixLoggerFor{Client,Server,ServerHandler}Transport`.
- **Dependencies:** grpc logging packages.
- **Integration role:** Adds pointer-scoped prefixes to make concurrent transport logs attributable.
- **Risks:** Low functional risk; affects observability clarity.
- **Study notes:** Useful when tracing races/state transitions in client/server transport logs.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/proxy.go`
- **Purpose:** HTTP CONNECT proxy dial and handshake support for client transport.
- **Important symbols/config:** `proxyDial`, `doHTTPConnectHandshake`, `proxyAuthHeaderKey`, `bufConn`, basic auth generation.
- **Dependencies:** `net/http`, `httputil`, `proxyattributes`, resolver address, internal net dialer.
- **Integration role:** Used in client dialing when resolver address carries proxy options.
- **Risks:** CONNECT failure surfaces raw proxy responses; buffered extra bytes handling via `bufConn` is essential to avoid losing prefetched data.
- **Study notes:** Follow from `http2_client.dial()` path where proxy attributes override direct dial.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/server_stream.go`
- **Purpose:** Server-side stream façade exposing read/write/header/trailer APIs over shared `Stream`.
- **Important symbols/config:** `headerSent` atomic, `hdrMu`, `SetHeader`, `SetTrailer`, `SetSendCompress`, `ClientAdvertisedCompressors`.
- **Dependencies:** internal server transport interface (`writeHeader/write/writeStatus`, window ops), metadata/status/mem.
- **Integration role:** Stream object passed to RPC handlers; mediates safe header/trailer mutation and transport I/O.
- **Risks:** Header/trailer mutation ordering is strict; calling after stream done or header sent returns errors.
- **Study notes:** Header-sent state uses both atomic flag and `hdrMu`-protected metadata; review with `http2_server.writeHeader/writeStatus`.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/transport/transport.go`
- **Purpose:** Core transport abstractions, common stream machinery, buffering, errors, and config/interfaces for client/server transports.
- **Important symbols/config:** `Stream`, `recvBuffer`, `recvBufferReader`, `transportReader`, `ClientTransport`/`ServerTransport`, `ServerConfig`, `ConnectOptions`, `CallHdr`, `ConnectionError`, `ContextErr`.
- **Dependencies:** context/net/io/sync/atomic plus grpc credentials/metadata/status/channelz/keepalive/stats/tap/mem.
- **Integration role:** Shared contract and data-plane primitive layer used by all concrete transports in this package.
- **Risks:** Context-cancel behavior in client recv path intentionally delays cancellation behind buffered data to avoid trailer race; subtle and easy to misinterpret in debugging.
- **Study notes:** Read this first when onboarding; it defines lifecycle/state model (`streamActive`→`streamDone`, `reachable/closing/draining`) used everywhere else.


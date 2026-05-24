# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/handler_server.go

Source group: `group-028198-26e10d0fe737`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/bdp_estimator.go`
- **Purpose:** Adaptive bandwidth-delay product (BDP) estimator to grow HTTP/2 flow-control windows dynamically.
- **Important symbols/config:** `bdpLimit` (16 MiB cap), smoothing `alpha`, growth heuristics `beta`/`gamma`, sentinel `bdpPing`, `bdpEstimator.add()/timesnap()/calculate()`.
- **Dependencies:** `time`, `sync`; callback `updateFlowControl` (provided by client/server transports).
- **Integration role:** `http2_client` and `http2_server` call `add()` on data receive, send `bdpPing`, and call `calculate()` on ping ACK; successful estimate triggers window/settings updates.
- **Risks:** RTT smoothing logic appears aggressive after bootstrap (`+ (rttSample-rtt)*alpha` with `alpha=0.9`); if intentional, it favors recency strongly. Equality check `bwCurrent == bwMax` depends on float exactness.
- **Study notes:** Trace full loop in `handleData` + `handlePing` + `updateFlowControl` to understand when window increases happen and how often.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/client_stream.go`
- **Purpose:** Client-side stream object wrapping shared `Stream` with client-transport-specific lifecycle/metadata APIs.
- **Important symbols/config:** `done`, `headerChan`, `status`, `headerValid`, `noHeaders`, atomics `bytesReceived`/`unprocessed`; methods `Header()`, `TrailersOnly()`, `Status()`, `Close()`, `Write()`.
- **Dependencies:** `http2`, `metadata`, `status`, `mem`, `stats`, atomic primitives.
- **Integration role:** Used by `http2Client`; delegates I/O/window ops to `ct.write/closeStream/adjustWindow/updateWindow`.
- **Risks:** Header/status reads are correctness-sensitive; callers must respect `waitOnHeader()` / `Done()` ordering to avoid stale assumptions.
- **Study notes:** Compare with `operateHeaders()` and `closeStream()` in `http2_client.go` to map when `headerChan` closes and `status` is finalized.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/controlbuf.go`
- **Purpose:** Central control-plane queue between transport logic and `loopyWriter`; serializes frame/control actions and enforces throttling.
- **Important symbols/config:** `controlBuffer` (`put/get/finish/throttle`), transport-response throttling (`maxQueuedTransportResponseFrames`, `trfChan`), control item types (`headerFrame`, `dataFrame`, `cleanupStream`, `goAway`, etc.), `loopyWriter.run()/handle()/processData()`.
- **Dependencies:** `http2`, `hpack`, `mem`, `net`, `grpclog`, `runtime`, `sync/atomic`.
- **Integration role:** Both client/server transports enqueue items; loopy translates them to HTTP/2 frames and manages stream scheduling, flow-control send quotas, cleanup.
- **Risks:** High concurrency complexity (lock ordering, stream map/list invariants, buffer ownership/freeing). `finish()` correctness is critical to avoid leaks/orphaned callbacks.
- **Study notes:** This is the core of write-path behavior; study state transitions of `outStream.state` and trailer/cleanup sequencing in `processData()`.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/defaults.go`
- **Purpose:** Shared transport defaults/constants for keepalive, flow-control, stream limits, and header list sizes.
- **Important symbols/config:** `defaultWindowSize`, `initialWindowSize`, keepalive defaults, `maxWindowSize`, `defaultWriteQuota`, `default*HeaderListSize`, `upcomingDefaultHeaderListSize`, exported `MaxStreamID`.
- **Dependencies:** `math`, `time`.
- **Integration role:** Consumed across client/server setup and flow-control logic.
- **Risks:** Default changes alter wire behavior and compatibility/perf; `upcomingDefaultHeaderListSize` warning path indicates future tightening.
- **Study notes:** Track where each default is overridden by `ConnectOptions`/`ServerConfig`.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/flowcontrol.go`
- **Purpose:** Flow-control primitives for outbound write quota and inbound per-transport/per-stream windows.
- **Important symbols/config:** `writeQuota.get/replenish`, `trInFlow` (transport inbound window accounting), `inFlow` (`maybeAdjust/onData/onRead`, `delta` behavior for large reads).
- **Dependencies:** `sync`, `sync/atomic`, `math`.
- **Integration role:** Used by stream read/write paths and by transports for WINDOW_UPDATE emission decisions.
- **Risks:** Mis-accounting causes stalls or protocol violations; `maybeAdjust()` and `delta` logic are subtle and easy to regress.
- **Study notes:** Verify invariants: `pendingData+pendingUpdate <= limit+delta`, window updates at quarter-threshold, and `maxWindowSize` clamp.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/handler_server.go`
- **Purpose:** HTTP handler-based server transport (`grpc.Server.ServeHTTP`) using `net/http` HTTP/2 stack instead of low-level frame loop.
- **Important symbols/config:** `NewServerHandlerTransport`, `serverHandlerTransport`, serialized `writes` channel, `HandleStreams` single-stream model, metadata decode/encode helpers, `mapRecvMsgError`.
- **Dependencies:** `net/http`, `http2`, `metadata`, `status/codes`, `peer`, `stats`, `mem`, `proto`.
- **Integration role:** Alternate server transport path for environments using `http.Handler` routing.
- **Risks:** Single-request transport semantics differ from raw HTTP/2 server transport; `Drain()` unimplemented (panic) is intentional but important for callers.
- **Study notes:** Contrast with `http2_server.go` for feature parity gaps (flow-control hooks are no-op here).

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/http2_client.go`
- **Purpose:** Full HTTP/2 client transport implementation: dialing/handshake, stream creation, frame reader/writer, keepalive, GOAWAY, flow control.
- **Important symbols/config:** `http2Client` state, `NewHTTP2Client`, `NewStream`, `closeStream`, `handle*` frame handlers, `keepalive`, `updateFlowControl`, stream quota (`maxConcurrentStreams`, `streamQuota`).
- **Dependencies:** extensive grpc internals (`channelz`, creds, metadata, stats, proxy attrs, resolver, keepalive), `http2/hpack`, `mem`.
- **Integration role:** Main client-side transport used by grpc-go channels; coordinates with `controlBuffer`, `loopyWriter`, and `ClientStream`.
- **Risks:** Very high state complexity (draining/closing, multiple GOAWAY, retries, context cancellation races); header-size enforcement and auth metadata paths can fail stream creation.
- **Study notes:** Follow critical paths: `NewStream` admission, `reader` dispatch, `handleGoAway`, and `Close` sequencing with writer/reader goroutines.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/http2_server.go`
- **Purpose:** Full HTTP/2 server transport implementation: preface/settings, stream lifecycle, frame handling, keepalive enforcement, graceful drain.
- **Important symbols/config:** `http2Server`, `NewServerTransport`, `operateHeaders`, `HandleStreams`, `writeHeader/writeStatus`, `finishStream/closeStream`, keepalive policy (`pingStrikes`, `kep`), two-phase GOAWAY.
- **Dependencies:** `http2/hpack`, grpc internals (`channelz`, `grpcutil`, `status`, `tap`, `keepalive`), `mem`.
- **Integration role:** Primary server-side transport for grpc-go `Server`.
- **Risks:** Protocol-compliance logic is dense (A41 header rules, stream ID monotonicity, early abort path). Concurrency between read loop, loopy writer, and stream handlers is delicate.
- **Study notes:** Key invariants: `maxStreamID` lock usage, active stream map lifecycle, and GOAWAY/ping handshake during drain.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/http_util.go`
- **Purpose:** Shared HTTP/2 utility layer: header/metadata encoding, timeout parsing, framer abstraction, buffered I/O pools, dial target parsing.
- **Important symbols/config:** `http2MaxFrameLen`, `http2ErrConvTab`, `HTTPStatusConvTab`, reserved header filters, `encode/decode*` helpers, `framer.readFrame()/writeData()`, `bufWriter`.
- **Dependencies:** `http2`, `hpack`, `mem`, env-config/read-buffer pooling utilities.
- **Integration role:** Foundation used by both client/server transports and handler path.
- **Risks:** Binary metadata and grpc-message percent-encoding must remain wire-compatible; framer/data-frame pool handling must avoid leaks/corruption.
- **Study notes:** `readDataFrame()` padded-frame path and buffer-pool threshold behavior are good targets for careful review/tests.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/logging.go`
- **Purpose:** Transport-scoped logger setup with pointer-prefixed component loggers.
- **Important symbols/config:** package-level `logger`, `prefixLoggerFor*Transport`.
- **Dependencies:** `grpclog`, internal prefix logger wrapper.
- **Integration role:** Used by client/server/handler transports and loopy/control paths for contextual logs.
- **Risks:** Low; mostly observability utility.
- **Study notes:** Useful for tracing connection-level events in complex lifecycle issues.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/proxy.go`
- **Purpose:** HTTP CONNECT proxy dialing and handshake support for client transport.
- **Important symbols/config:** `proxyDial`, `doHTTPConnectHandshake`, `proxyAuthHeaderKey`, `bufConn` to preserve buffered bytes, `basicAuth`.
- **Dependencies:** `net/http`, `httputil`, `proxyattributes`, grpc internal dialer.
- **Integration role:** Invoked from `dial()` in `http2_client.go` when proxy attributes are present.
- **Risks:** Handshake failures include full dumped proxy response (sensitive data exposure risk in logs if surfaced upstream).
- **Study notes:** `bufConn` behavior is important for TLS-over-CONNECT correctness when response reader buffers extra bytes.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/server_stream.go`
- **Purpose:** Server-side stream wrapper exposing read/write/header/trailer/status APIs over shared `Stream`.
- **Important symbols/config:** `ServerStream` fields (`hdrMu`, `headerSent`, `cancel`, compressors), methods `SendHeader`, `Write`, `WriteStatus`, `SetHeader`, `SetTrailer`, `SetSendCompress`.
- **Dependencies:** `metadata`, `status`, `mem`, `atomic`, `context`.
- **Integration role:** Created by server transports; delegates transport-specific operations via `internalServerTransport`.
- **Risks:** Header/trailer mutation ordering is strict; concurrent use outside contract can trigger `ErrIllegalHeaderWrite` or races if misused.
- **Study notes:** Align API behavior with `http2_server.writeHeader/writeStatus` and handler-based transport equivalents.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/transport.go`
- **Purpose:** Core transport abstractions and shared machinery: stream model, recv buffering, reader/window integration, interfaces, common errors/config.
- **Important symbols/config:** `Stream`, `recvBuffer`, `recvBufferReader`, `transportReader`, stream states, `ClientTransport`/`ServerTransport` interfaces, `ConnectOptions`, `ServerConfig`, `CallHdr`, error types (`ConnectionError`, `ErrConnClosing`, `errStreamDrain`).
- **Dependencies:** `context`, `http2`, grpc public packages (`status`, `metadata`, `keepalive`, creds, stats, channelz), `mem`.
- **Integration role:** Contract and shared implementation layer used by all transport variants in this package.
- **Risks:** Cancellation semantics in `recvBufferReader` intentionally trade immediate cancel for trailer-race correctness; easy area for subtle behavior regressions.
- **Study notes:** Start here for architecture, then map concrete behavior in `http2_client.go`, `http2_server.go`, and `controlbuf.go`.


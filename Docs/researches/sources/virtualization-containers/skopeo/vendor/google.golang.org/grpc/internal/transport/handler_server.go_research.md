# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/transport/handler_server.go

Source group: `group-037732-cd91c38f820f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/transport/bdp_estimator.go`
- **Purpose:** Adaptive bandwidth-delay product (BDP) estimator that grows HTTP/2 flow-control windows when observed link capacity supports it.
- **Key symbols/config:** `bdpLimit` (16MB cap), smoothing/threshold constants `alpha`, `beta`, `gamma`, sentinel `bdpPing`.
- **Core flow:** `add()` starts a sampling cycle and asks caller to send ping; `timesnap()` records send time; `calculate()` on ping ACK updates RTT/bandwidth estimates and may call `updateFlowControl`.
- **Dependencies:** `ping` type and ping write/ack pipeline in loopy/client/server transport.
- **Integration role:** Feeds `http2Client.updateFlowControl()` / `http2Server.updateFlowControl()` to raise connection + stream windows dynamically.
- **Risks:** Correctness depends on ping timestamping order (`timesnap` must run when ping actually writes); estimator is optimistic (`gamma=2`) and may overshoot on volatile links.
- **Study notes:** Trace from `handleData()` (client/server) → `bdpEst.add()`/`bdpPing` → `handlePing()` ACK → `calculate()`.

### `.../client_stream.go`
- **Purpose:** Client-side stream wrapper over shared `Stream` with HTTP/2-client-specific lifecycle and metadata/status handling.
- **Key symbols:** `ClientStream`, `headerChan`, `done`, `status`, atomics `bytesReceived` / `unprocessed`.
- **Core flow:** `Read` increments receive metrics; `Write` delegates to transport; `Close` maps to `closeStream` + cancel reset semantics; `Header`/`RecvCompress` block via `waitOnHeader`.
- **Dependencies:** `http2Client`, `status`, `metadata`, HTTP/2 err codes.
- **Integration role:** API surface used by upper gRPC layers for per-RPC I/O and terminal status.
- **Risks:** Header/status visibility is race-sensitive; correctness relies on `headerChan` close discipline in transport.
- **Study notes:** Pair with `http2_client.go` (`newStream`, `operateHeaders`, `closeStream`).

### `.../controlbuf.go`
- **Purpose:** Central control-plane queue and loopy writer scheduler for outgoing HTTP/2/control actions.
- **Key symbols/config:** `controlBuffer`, `cbItem` variants (`headerFrame`, `dataFrame`, `cleanupStream`, etc.), `maxQueuedTransportResponseFrames=50`, `loopyWriter`.
- **Core flow:** Producers enqueue control items; loopy goroutine `run()` drains queue, mutates stream/send state, emits frames, and round-robins active data streams with flow-control limits.
- **Dependencies:** `http2`, `hpack`, `mem`, `bdpEstimator`, connection framer.
- **Integration role:** Serialization boundary between many goroutines and single wire-writer; implements fairness + batching.
- **Risks:** Backpressure/throttle bugs can stall transport; cleanup paths must free buffers (`data.Free`) to avoid leaks; subtle ordering around trailers/cleanup.
- **Study notes:** Understand item lifecycle (`put/get/finish`) first, then `loopyWriter.processData()` for throughput behavior.

### `.../defaults.go`
- **Purpose:** Shared transport defaults (flow control sizes, keepalive timings, max header sizes, write quota, stream-id ceiling).
- **Key symbols:** `defaultWindowSize`, `defaultWriteQuota`, `maxWindowSize`, `MaxStreamID`, keepalive defaults.
- **Integration role:** Baseline for both client and server transport initialization and policy.
- **Risks:** Behavior changes globally if these constants drift; `MaxStreamID` is mutable for tests.
- **Study notes:** Cross-reference usage in `http2_client.go`, `http2_server.go`, `flowcontrol.go`.

### `.../flowcontrol.go`
- **Purpose:** Implements outbound scheduling quota (`writeQuota`) and inbound flow-control accounting (`trInFlow`, `inFlow`).
- **Key symbols:** `writeQuota.get/replenish`, `inFlow.maybeAdjust/onData/onRead`, `trInFlow.onData/reset`.
- **Core behavior:** Stream writes consume soft quota before enqueue; reads trigger window updates in chunks (typically 1/4 window) to reduce frame chatter.
- **Dependencies:** atomics, `maxWindowSize`, transport update-window calls.
- **Integration role:** Enforces HTTP/2 flow-control safety while balancing throughput.
- **Risks:** Mis-accounting can cause deadlock or flow-control protocol errors; `maybeAdjust`’s delta path is subtle for large reads.
- **Study notes:** Follow `Stream.read*()` → `requestRead/updateWindow` callbacks into these structs.

### `.../handler_server.go`
- **Purpose:** Alternative server transport for `grpc.Server.ServeHTTP`, built on Go `net/http` HTTP/2 handler instead of raw frame engine.
- **Key symbols:** `serverHandlerTransport`, `NewServerHandlerTransport`, `runStream`, `writeStatus`, metadata/header parsing.
- **Core behavior:** Validates HTTP method/content-type/HTTP2, builds one `ServerStream` per HTTP request, serializes writes via `writes` channel.
- **Dependencies:** `net/http`, `http2`, metadata codecs, stats handler.
- **Integration role:** Bridges gRPC semantics onto standard HTTP handler pipeline.
- **Risks:** `Drain()` is unimplemented (panic); concurrency correctness depends on serialized `do()` path; request body goroutine lifecycle must close cleanly.
- **Study notes:** Compare with full transport in `http2_server.go` to see feature gaps and simplifications.

### `.../http2_client.go`
- **Purpose:** Full client-side HTTP/2 transport: dial/handshake, stream creation, frame reader/writer orchestration, keepalive, GOAWAY handling.
- **Key symbols:** `http2Client`, `NewHTTP2Client`, `NewStream`, `handleData`, `operateHeaders`, `closeStream`, `keepalive`.
- **Core behavior:**  
  - Establishes conn + creds handshake + initial SETTINGS/WINDOW_UPDATE.  
  - Uses `controlBuffer`/`loopyWriter` for writes and dedicated reader loop for incoming frames.  
  - Maintains stream quota (`maxConcurrentStreams`), state transitions (`reachable/draining/closing`), and per-stream lifecycle.
- **Dependencies:** credentials bundles, channelz/stats, proxy support, flow-control/BDP estimator, HPACK.
- **Integration role:** Primary transport implementation behind gRPC client RPCs.
- **Risks:** High concurrency complexity (mutex + controlbuf + atomics); GOAWAY multi-frame semantics and stream retry flags (`unprocessed`) are subtle; keepalive misuse can trigger server throttle.
- **Study notes:** Best reading order: constructor → `NewStream` path → reader handlers (`operateHeaders`, `handleGoAway`) → shutdown (`GracefulClose`, `Close`).

### `.../http2_server.go`
- **Purpose:** Full server-side HTTP/2 transport: connection preface/settings, stream acceptance, frame dispatch, keepalive enforcement, graceful draining.
- **Key symbols:** `http2Server`, `NewServerTransport`, `operateHeaders`, `writeHeader/writeStatus`, `finishStream/closeStream`, `Drain`.
- **Core behavior:** Parses incoming HEADERS into `ServerStream`, enforces protocol/A41 checks, routes DATA/flow-control, writes responses via loopy/control buffer, and manages connection lifecycle.
- **Dependencies:** `http2`, `hpack`, stats/channelz, keepalive policy, tap handlers, BDP estimator.
- **Integration role:** Main wire-level server transport for gRPC server.
- **Risks:** Many protocol edge cases (authority/host/method/content-type/header size); ping-strike enforcement can disconnect noisy clients; graceful GOAWAY uses two-phase logic and timing.
- **Study notes:** Focus on `operateHeaders` validation matrix and `outgoingGoAwayHandler` behavior under drain.

### `.../http_util.go`
- **Purpose:** Transport-level HTTP/2 utilities: status/code maps, metadata encoding/decoding, timeout parsing, buffered writer, custom framer with pooled DATA-frame reads.
- **Key symbols:** `http2ErrConvTab`, `HTTPStatusConvTab`, `encode/decodeMetadataHeader`, `decodeTimeout`, `bufWriter`, `framer.readFrame/readDataFrame`, `ParseDialTarget`.
- **Dependencies:** `http2`, `hpack`, `mem.BufferPool`, base64/URL parsing.
- **Integration role:** Shared plumbing used by both client and server transports.
- **Risks:** Framing path must preserve protocol invariants (padding, streamID checks); buffer-pool handling must avoid leaks/dangling references.
- **Study notes:** `framer.readDataFrame()` is key for performance/memory behavior.

### `.../logging.go`
- **Purpose:** Transport-scoped logging helpers with per-transport prefix tagging.
- **Key symbols:** global `logger`, `prefixLoggerFor{Client,Server,ServerHandler}Transport`.
- **Integration role:** Standardized logging context for debug/diagnostic paths.
- **Risks:** Minimal; mostly observability plumbing.
- **Study notes:** Check callers for log-level-gated diagnostics (`logLevel` constant in `transport.go`).

### `.../proxy.go`
- **Purpose:** HTTP CONNECT proxy handshake support for client dial path.
- **Key symbols:** `proxyDial`, `doHTTPConnectHandshake`, `proxyAuthHeaderKey`, `bufConn`.
- **Core behavior:** Dials proxy target, sends CONNECT with optional basic auth, validates `200 OK`, preserves buffered bytes via `bufConn`.
- **Dependencies:** resolver address attrs (`proxyattributes`), `net/http`, `httputil`.
- **Integration role:** Used by `http2_client.dial()` when resolver provides proxy options.
- **Risks:** CONNECT failure surfaces full dumped response (may expose sensitive info in logs if propagated); auth is basic-only here.
- **Study notes:** Examine interplay with `connectCtx` cancellation in `NewHTTP2Client`.

### `.../server_stream.go`
- **Purpose:** Server-facing stream object methods layered over shared `Stream` and `internalServerTransport`.
- **Key symbols:** `ServerStream`, header/trailer mutators (`SetHeader`, `SetTrailer`, `SendHeader`, `WriteStatus`), `headerSent` atomic.
- **Dependencies:** `metadata`, `status`, `mem`, context/state primitives from `transport.go`.
- **Integration role:** API used by RPC handlers and server internals for per-stream read/write and metadata control.
- **Risks:** Header/trailer mutation ordering is strict; concurrent writes and metadata updates can violate expectations if not serialized by caller.
- **Study notes:** Pair with server transport write paths in `http2_server.go` and `handler_server.go`.

### `.../transport.go`
- **Purpose:** Core transport abstractions and shared machinery: stream model, recv buffering/reading, interfaces, config structs, common errors/states.
- **Key symbols:** `Stream`, `recvBuffer`, `recvBufferReader`, `transportReader`, `ClientTransport`/`ServerTransport`, `ServerConfig`, `ConnectOptions`, `CallHdr`, `ConnectionError`.
- **Core behavior:** Provides generic stream read pipeline with flow-control callbacks and context/error mapping (`ContextErr`).
- **Dependencies:** credentials, keepalive, metadata, stats/channelz, mem.
- **Integration role:** Foundation contracts that `http2_client`, `http2_server`, and handler transport implement.
- **Risks:** Cancellation semantics in client recv path intentionally delay ctx error to preserve trailer races; easy to misunderstand when debugging.
- **Study notes:** Start here for type/state model, then read `flowcontrol.go`, then client/server implementations.


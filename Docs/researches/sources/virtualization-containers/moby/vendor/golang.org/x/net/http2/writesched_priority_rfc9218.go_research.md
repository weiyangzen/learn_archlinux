# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go

Source group: `group-034268-cdad164a8938`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/transport.go`
- **Purpose**: Core legacy/client-managed HTTP/2 transport implementation (connection lifecycle, stream state, frame I/O, retries/abort semantics, flow control, gzip decode).
- **Important symbols/configuration**: `ClientConn`, `clientStream`, `configureTransports`, `roundTripOpt`, `newClientConn`, `readLoop`, `process*` frame handlers, `StrictMaxConcurrentStreams`, `idleTimeout/readIdleTimeout/pingTimeout`, `ErrNoCachedConn`, `noDialH2RoundTripper`, gzip pool helpers.
- **Dependencies**: `net/http`, `httptrace`, `tls/net`, `hpack`, `httpcommon`, `httpguts`, framing primitives (`Framer`, frames, settings), sync primitives (`mu/wmu/cond`).
- **Integration role**: Drives request/response behavior when x/net manages HTTP/2 connections directly; also bridges with `net/http.Transport` via protocol registration and `TLSNextProto`.
- **Risks**: High lock complexity (`mu`, `wmu`, `reqHeaderMu`) and subtle races around cancel/body close; retry safety depends on request body replayability; flow-control/window update correctness is fragile; GOAWAY/RST handling impacts idempotent retry behavior.
- **Study notes**: Follow request lifecycle in order: `roundTripOpt` -> pool selection -> `internalRoundTrip` -> `writeRequest` -> `readLoop` callbacks -> `cleanupWriteRequest`. Then trace flow-control bookkeeping (`awaitFlowControl`, `processData`, response body `Read/Close`).

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/transport_common.go`
- **Purpose**: Public/common transport API and shared logic for both legacy and wrapped modes.
- **Important symbols/configuration**: `Transport` fields (dialers, TLS, pooling, compression, limits/timeouts, `CountError`), `ClientConnPool`, `ClientConnState`, `RoundTripOpt`, `roundTripViaPool`, `shouldRetryRequest`.
- **Dependencies**: `tls`, `net/http`, `idna`, retry/backoff timing, atomic reuse tracking.
- **Integration role**: Defines the user-facing contract; provides retry policy and dialing policy used by both build-tag variants.
- **Risks**: Retry path can fail for non-rewindable bodies; `OnlyCachedConn` marked historically broken; ALPN/TLS negotiation mismatch returns hard errors.
- **Study notes**: Treat this file as the control plane for configuration semantics; behavior details are implemented in `transport.go` or `transport_wrap.go`.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/transport_wrap.go`
- **Purpose**: Go 1.27+ non-legacy mode that wraps `net/http.Transport`’s native HTTP/2 instead of reimplementing everything.
- **Important symbols/configuration**: Build tag `go1.27 && !http2legacy`; `transportConfig` callbacks (`Registered`, `HTTP2Config`, `ExternalRoundTrip`, dial/context hooks), wrapper `ClientConn` with state mirroring.
- **Dependencies**: `net/http` new protocol registration APIs (`RegisterProtocol("http/2", ...)`, `NewClientConn`), context key handoff for custom dialing and injected conns.
- **Integration role**: Delegates core connection management to stdlib while preserving x/net/http2 API compatibility.
- **Risks**: Behavior differences vs legacy path (state/race semantics, tracing detail); context-key-based handoff is implicit and easy to misuse if integrating custom code.
- **Study notes**: Compare this with legacy `transport.go` to understand which responsibilities moved into stdlib and which remain in x/net glue.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/unencrypted.go`
- **Purpose**: Safe extraction of unencrypted `net.Conn` from a `*tls.Conn` wrapper used for h2c-style internal handoff paths.
- **Important symbols/configuration**: `nextProtoUnencryptedHTTP2`, `unencryptedNetConnFromTLSConn`.
- **Dependencies**: `tls.Conn.NetConn()`, interface assertion requiring `UnencryptedNetConn()`.
- **Integration role**: Supports `TLSNextProto` plumbing where non-TLS HTTP/2 is tunneled through a TLS-shaped hook point.
- **Risks**: If wrapper type is unexpected, request path fails with explicit error; this is intentionally strict to prevent accidental plaintext downgrade.
- **Study notes**: Read alongside `configureTransports` in `transport.go` where `nextProtoUnencryptedHTTP2` is registered.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/write.go`
- **Purpose**: Frame-writing primitives and server-side write request types (HEADERS/DATA/PING/SETTINGS/GOAWAY/WINDOW_UPDATE/PUSH_PROMISE).
- **Important symbols/configuration**: `writeFramer`, `writeContext`, `writeResHeaders`, `writePushPromise`, `splitHeaderBlock`, `encodeHeaders`, `writeEndsStream`.
- **Dependencies**: `Framer`, `hpack`, `httpcommon`, `httpguts`.
- **Integration role**: Shared write abstractions consumed by write schedulers and server connection writer loops.
- **Risks**: Header encoding/validation mistakes can create protocol errors; buffer-size assumptions (`splitHeaderBlock` fixed 16KB) affect framing overhead.
- **Study notes**: Focus on how each `write*` type maps to exact frame emission and whether it flushes.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched.go`
- **Purpose**: Core scheduler data structures for frame queuing and flow-control-aware frame consumption.
- **Important symbols/configuration**: `FrameWriteRequest`, `Consume`, `writeQueue`, `writeQueuePool`, `replyToWriter`.
- **Dependencies**: Stream flow-control fields (`stream.flow`, `sc.maxFrameSize`) and `writeData` frame type.
- **Integration role**: Mechanical substrate used by concrete schedulers (priority/random/round-robin).
- **Risks**: Panics on misuse (`unknown stream`, unbuffered done channel); partial frame splitting correctness is critical for flow-control accounting.
- **Study notes**: `Consume` is the key: it enforces flow/window limits and may split DATA frames into consumed/rest.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_common.go`
- **Purpose**: Shared scheduler interface definitions and stream-open options.
- **Important symbols/configuration**: `WriteScheduler`, `OpenStreamOptions` (`PusherID`, initial `priority`).
- **Dependencies**: `FrameWriteRequest`, `PriorityParam`.
- **Integration role**: Contract implemented by all scheduler strategies.
- **Risks**: API is deprecated; custom external schedulers are legacy surface and can diverge from modern priority behavior.
- **Study notes**: Useful as interface reference before reading concrete implementations.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_priority_rfc7540.go`
- **Purpose**: Deprecated RFC 7540 dependency-tree scheduler implementation.
- **Important symbols/configuration**: `PriorityWriteSchedulerConfig`, `priorityNodeRFC7540`, `walkReadyInOrder`, subtree byte accounting, closed/idle node retention.
- **Dependencies**: Tree operations, stream priority params, `writeQueue`.
- **Integration role**: Legacy strict-priority scheduling path; historically supported custom scheduler selection.
- **Risks**: Complexity and known issues (explicitly deprecated); tree retention tuning impacts memory/perf and fairness.
- **Study notes**: Understand selection rule via `Less` (bytes/weight ratio) and throttling behavior for out-of-order writes.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go`
- **Purpose**: Scheduler using RFC 9218 urgency/incremental model.
- **Important symbols/configuration**: `priorityWriteSchedulerRFC9218`, `heads[8][2]`, `priorityUpdateBuf`, incremental vs non-incremental treatment in `Pop`.
- **Dependencies**: `PriorityParam` urgency/incremental fields, `writeQueue`.
- **Integration role**: Modernized priority semantics versus old dependency tree.
- **Risks**: Starvation/fairness tradeoffs depend on urgency mix; buffered `PRIORITY_UPDATE` only stores latest per stream.
- **Study notes**: `Pop` policy is the core: control first, then urgency order, then incremental toggling and queue rotation strategy.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_random.go`
- **Purpose**: Minimal scheduler ignoring priorities.
- **Important symbols/configuration**: `randomWriteScheduler`, `zero` control queue, per-stream map queues.
- **Dependencies**: `writeQueue`, `FrameWriteRequest`.
- **Integration role**: Simple fallback/legacy scheduler where priority fidelity is not needed.
- **Risks**: Iteration over map gives non-deterministic stream choice; can produce unstable fairness/latency under load.
- **Study notes**: Good baseline implementation to understand scheduler interface without tree/ring complexity.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/writesched_roundrobin.go`
- **Purpose**: Deterministic round-robin scheduler across open streams.
- **Important symbols/configuration**: `roundRobinWriteScheduler`, circular linked-list `head`, control queue precedence.
- **Dependencies**: `writeQueue`, `FrameWriteRequest`.
- **Integration role**: Balanced, simple alternative to random and priority schedulers.
- **Risks**: Ignores HTTP priority semantics; closed/non-open stream DATA pushes panic by design.
- **Study notes**: Compare with RFC9218 scheduler to see differing fairness goals: strict round-robin versus urgency/incremental-aware dispatch.


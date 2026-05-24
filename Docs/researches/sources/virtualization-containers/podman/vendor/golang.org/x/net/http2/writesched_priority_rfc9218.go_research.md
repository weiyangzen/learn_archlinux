# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go

Source group: `group-035828-9e9634e1530e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport.go)
- Purpose: Legacy/full HTTP/2 client transport implementation (connection pool integration, stream lifecycle, frame I/O, flow control, retries/abort behavior).
- Important symbols/configuration: `Transport` helpers (`roundTripOpt`, `newClientConn`, `idleConnTimeout`), `ClientConn` (state, locks, settings, timers), `clientStream` (per-request state), flow-control defaults (`transportDefaultConnFlow`, `transportDefaultStreamFlow`), `ErrNoCachedConn`.
- Dependencies: `hpack` encoder/decoder, `Framer`, `httpcommon.EncodeHeaders`, `httptrace`, `httpguts`, `tls/net/http` internals, `clientConnPool`.
- Integration role: Core engine used by `Transport.RoundTrip`, including handshake/preface/settings, `readLoop` frame dispatch, request header/body write path, response decode/decompress, GOAWAY/RST/ping handling, and backpressure.
- Risks: Complex lock ordering (`reqHeaderMu` -> `mu`/`wmu`) can deadlock if violated; many concurrent cancellation/error races; correctness depends on subtle flow-control accounting and stream reset/ping heuristics; retry semantics are constrained by request body replayability.
- Study notes: Trace hot path `roundTripViaPool -> ClientConn.RoundTrip -> writeRequest -> readLoop`; focus on `cleanupWriteRequest`, `processSettingsNoWrite`, `processData`, and gzip wrapper concurrency (`errConcurrentReadOnResBody`).

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport_common.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport_common.go)
- Purpose: Shared public API/types and cross-implementation logic for HTTP/2 transport.
- Important symbols/configuration: `Transport` options (dialers, header table/frame sizes, keepalive/ping timeouts, `StrictMaxConcurrentStreams`, `CountError`), `ClientConnPool`, `ClientConnState`, `RoundTripOpt`.
- Dependencies: `net/http`, `tls`, `idna` for authority normalization, atomic reuse flag, jittered retry backoff.
- Integration role: Provides `RoundTrip`/`RoundTripOpt` entry, pool routing (`roundTripViaPool`), retry policy (`shouldRetryRequest`, `canRetryError`), ALPN-validated TLS dialing.
- Risks: Retry loop can amplify load during repeated failures; request replay fails without `GetBody`; behavior differs depending on error class (`errClientConnUnusable`, GOAWAY, refused stream).
- Study notes: Compare retry policy with application idempotency expectations; inspect how `authorityAddr` canonicalization affects pool keying.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport_wrap.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/transport_wrap.go)
- Purpose: Go 1.27+ wrapper mode that delegates most HTTP/2 transport work to `net/http.Transport`.
- Important symbols/configuration: `transportConfig` bridge (`HTTP2Config`, `DialFromContext`, `ExternalRoundTrip`), context keys (`http2TransportContextKey`, `netConnContextKey`), wrapper `ClientConn` over `http.ClientConn`.
- Dependencies: `net/http` protocol registration (`RegisterProtocol("http/2", ...)`), `errors.ErrUnsupported`, `slices.Contains`.
- Integration role: Keeps x/net `Transport` API compatibility while using stdlib connection management, except custom `ConnPool` path where x/net still runs pool/roundtrip logic.
- Risks: Behavior divergence vs legacy implementation; subtle dependence on stdlib protocol-registration contract (`panic` if mismatch); state fields (`pending`, `starting`, `reserved`) are approximations around stdlib APIs.
- Study notes: Key difference is responsibility split: stdlib handles most scheduling/conn state unless user sets `ConnPool`.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/unencrypted.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/unencrypted.go)
- Purpose: Safe helper for passing unencrypted h2 connections through TLSNextProto plumbing.
- Important symbols/configuration: `nextProtoUnencryptedHTTP2`, `unencryptedNetConnFromTLSConn`.
- Dependencies: `tls.Conn.NetConn()` and a required `UnencryptedNetConn()` wrapper interface.
- Integration role: Used during `TLSNextProto` handoff to recover underlying plaintext `net.Conn` for `http://` HTTP/2 flows.
- Risks: Hard-fails if wrapper contract is not present; protects against accidental TLS stripping misuse.
- Study notes: Small but security-sensitive boundary; verify all callers wrap the conn correctly.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/write.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/write.go)
- Purpose: Frame-writer primitives for server-side write path and scheduler integration.
- Important symbols/configuration: `writeFramer`, `writeContext`, concrete writers (`writeData`, `writeResHeaders`, `writePushPromise`, `writePing`, `writeSettingsAck`, etc.), `splitHeaderBlock`.
- Dependencies: `Framer`, `hpack`, `httpcommon` header normalization, HTTP header validity checks.
- Integration role: Encodes and writes HEADERS/CONTINUATION/DATA/control frames while respecting max frame chunking and wire-valid header filtering.
- Risks: Header filtering is permissive (invalid fields skipped, not always errored); mis-sized frame assumptions in `staysWithinBuffer` can affect scheduler buffering heuristics.
- Study notes: Useful anchor for understanding what scheduler emits versus what actually hits wire.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched.go)
- Purpose: Core scheduler request container (`FrameWriteRequest`) and queue mechanics.
- Important symbols/configuration: `FrameWriteRequest.Consume` (DATA splitting by flow-control and `maxFrameSize`), `writeQueue` two-stage queue, `writeQueuePool`.
- Dependencies: `stream.flow`, `stream.sc.maxFrameSize`, writer types from `write.go`.
- Integration role: Shared substrate for all scheduler implementations.
- Risks: Panics on contract violations (`shift` on empty queue, bad done channel usage); subtle correctness in partial-frame splitting and done-channel ownership.
- Study notes: `Consume` semantics explain how a single queued DATA frame becomes multiple wire frames under backpressure.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_common.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_common.go)
- Purpose: Defines `WriteScheduler` interface and `OpenStreamOptions`.
- Important symbols/configuration: `OpenStream`, `CloseStream`, `AdjustStream`, `Push`, `Pop`; `PusherID`, `priority`.
- Dependencies: Scheduler implementations and server connection write loop.
- Integration role: Abstraction point for pluggable scheduling policies.
- Risks: Marked deprecated; external implementations may be fragile against internal evolution.
- Study notes: Read together with `writesched.go` and concrete schedulers to see required invariants.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_priority_rfc7540.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_priority_rfc7540.go)
- Purpose: RFC 7540 dependency-tree scheduler (deprecated).
- Important symbols/configuration: `PriorityWriteSchedulerConfig`, `priorityNodeRFC7540` tree, `walkReadyInOrder`, throttling (`ThrottleOutOfOrderWrites`, `writeThrottleLimit`).
- Dependencies: `writeQueue`, `PriorityParam`, stream open/close/priority frames.
- Integration role: Implements weighted dependency scheduling with retained idle/closed nodes for better reprioritization fidelity.
- Risks: Known bugs/perf issues (explicitly deprecated); tree maintenance complexity and reparenting rules are error-prone.
- Study notes: Valuable for historical behavior and interop with clients using classic PRIORITY frames.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go)
- Purpose: Scheduler based on RFC 9218 urgency/incremental priorities.
- Important symbols/configuration: urgency/incremental heads `heads[8][2]`, per-stream `streamMetadata`, `priorityUpdateBuf` for late `PRIORITY_UPDATE`.
- Dependencies: `PriorityParam` with `urgency`/`incremental`, `writeQueue` ring logic.
- Integration role: Prioritizes control frames first, then lowest urgency; alternates incremental preference to split bandwidth between incremental/non-incremental at same urgency.
- Risks: Round-robin and alternation strategy is policy-heavy and may not match all workloads; assumes valid urgency index bounds.
- Study notes: This file captures the modern HTTP priority model replacing RFC 7540 trees.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_random.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_random.go)
- Purpose: Simple scheduler ignoring priorities.
- Important symbols/configuration: `randomWriteScheduler` with control queue plus per-stream map.
- Dependencies: `writeQueue`, `FrameWriteRequest.consume`.
- Integration role: Control frames first; otherwise picks whichever stream appears during map iteration.
- Risks: Nondeterministic stream fairness due to map iteration; deprecated for user-provided schedulers.
- Study notes: Good baseline for understanding minimum scheduling behavior.

## [sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_roundrobin.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/writesched_roundrobin.go)
- Purpose: Deterministic round-robin scheduler across open streams.
- Important symbols/configuration: circular linked-list of per-stream queues (`head`, `prev/next`), control queue precedence.
- Dependencies: `writeQueue`, stream lifecycle callbacks.
- Integration role: Balances writes across active streams when no control traffic is pending.
- Risks: Ignores semantic priorities; can underperform for latency-sensitive streams versus priority-aware schedulers.
- Study notes: Compare with random and RFC9218 schedulers to understand policy tradeoffs (fairness vs priority fidelity).


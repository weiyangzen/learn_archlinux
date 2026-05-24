# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go

Source group: `group-029123-b5187dd56d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/transport.go`
- Purpose: Core HTTP/2 client transport implementation (`Transport`, `ClientConn`, `clientStream`) handling dialing, ALPN, pooling, retries, stream lifecycle, flow control, framing, response decoding, and connection health.
- Important symbols/configuration: `Transport` knobs (`AllowHTTP`, compression toggle, header/frame/table limits, idle/read/ping/write timeouts, `StrictMaxConcurrentStreams`, `CountError`); `ConfigureTransports` wires HTTP/1 `net/http.Transport` to HTTP/2; `RoundTripOpt` + retry path (`shouldRetryRequest`, `canRetryError`); connection state via `ClientConnState`; graceful vs hard close (`Shutdown`, `Close`).
- Dependencies: `crypto/tls`, `net/http`, `httptrace`, `hpack`, `idna`, `httpcommon`, `httpguts`, plus flow-control/frame primitives from same `http2` package.
- Integration role: Bridge between `net/http` and HTTP/2 wire protocol, including transparent h2 upgrade paths, pooled connection reuse, and protocol-level compatibility behavior expected by stdlib.
- Risks: Complex lock choreography (`wmu` before `mu` in mixed paths), many goroutines/timers/channels, retry semantics depend on body replayability (`GetBody`), subtle flow-control accounting and stream reset/ping interactions, and behavior differences for strict concurrency/GOAWAY/error handling can affect throughput or failure modes.
- Study notes: Read in order `RoundTripOpt` → `ClientConn.roundTrip/writeRequest` → `readLoop` frame processors; track state mutations guarded by `mu` vs `wmu`; pay attention to `pendingResets` and gRPC ping workaround comments; this file defines most client-side behavior and invariants.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/unencrypted.go`
- Purpose: Safe extraction helper for passing plaintext HTTP/2 connections through `TLSNextProto` plumbing.
- Important symbols/configuration: `nextProtoUnencryptedHTTP2` marker key; `unencryptedNetConnFromTLSConn` expects `tc.NetConn()` to implement `UnencryptedNetConn() net.Conn`.
- Dependencies: `crypto/tls`, `net`, `errors`.
- Integration role: Used by transport configuration path to support unencrypted HTTP/2 handoff without confusing it with true TLS transport.
- Risks: If wrapper type is missing/incorrect, function errors and connection is closed by caller path; safety check intentionally fails closed.
- Study notes: Tiny but security-relevant shim; correctness depends on surrounding handoff wrapper implementation.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/write.go`
- Purpose: Defines frame-writer primitives used by server-side write scheduler and framing pipeline.
- Important symbols/configuration: `writeFramer` interface; concrete writers (`writeData`, `writeResHeaders`, `writePushPromise`, `writeSettings`, `writeGoAway`, ping/window update/100-continue/RST writers); `splitHeaderBlock` uses 16KB fragments; `encodeHeaders` sanitizes/lowercases/skips invalid/connection-specific headers.
- Dependencies: `Framer`, `hpack`, `httpcommon`, `httpguts`, `net/http`, `net/url`.
- Integration role: Converts higher-level response/control intents into ordered HTTP/2 frames consumable by scheduler/connection writer.
- Risks: Header omission is silent for invalid values; some writers flush immediately (`writeGoAway`) which affects buffering behavior; panic guards catch unexpected empty HPACK/nil writer misuse.
- Study notes: Pair with `writesched*.go`; this file is “what to write,” schedulers are “when to write.”

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched.go`
- Purpose: Shared scheduling abstractions and queue mechanics for HTTP/2 frame output ordering.
- Important symbols/configuration: `WriteScheduler` interface (`OpenStream/CloseStream/AdjustStream/Push/Pop`); `FrameWriteRequest` helpers (`StreamID`, `DataSize`, `Consume`, `replyToWriter`); `writeQueue` two-stage queue and reusable `writeQueuePool`.
- Dependencies: Internal types (`writeFramer`, `stream`, `PriorityParam`) and `fmt`.
- Integration role: Common contract for pluggable schedulers (priority/random/round-robin) used by server connection writer loop.
- Risks: API assumes strict call discipline (many panic-on-violation cases); partial DATA consumption mutates queued requests and flow budget, so misuse can break flow control/fairness.
- Study notes: Understand `Consume` first; all schedulers rely on it for flow-aware splitting and queue progression.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched_priority_rfc7540.go`
- Purpose: RFC 7540 dependency-tree priority scheduler implementation (deprecated but still present).
- Important symbols/configuration: `PriorityWriteSchedulerConfig` (`MaxClosedNodesInTree`, `MaxIdleNodesInTree`, `ThrottleOutOfOrderWrites`); `priorityNodeRFC7540` tree with weights/state/subtree bytes; `walkReadyInOrder` + sibling sorting by weight-adjusted sent bytes.
- Dependencies: `math`, `sort`, `fmt`, shared queue/scheduler primitives.
- Integration role: Legacy standards-based prioritization engine for server writes when using RFC7540 model.
- Risks: Complexity and known deprecation/perf issues (noted in comments); tree retention tuning impacts memory vs prioritization fidelity; throttling heuristics can affect latency/throughput unpredictably.
- Study notes: Focus on `AdjustStream` (dependency rewrites/exclusive logic) and `Pop` throttling behavior to reason about fairness.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go`
- Purpose: Priority scheduler aligned with RFC 9218 urgency/incremental model.
- Important symbols/configuration: `heads [8][2]*writeQueue` by urgency (`u=0..7`) and incremental flag; `streamMetadata`; `priorityUpdateBuf` caches PRIORITY_UPDATE for unopened streams; alternating `prioritizeIncremental` toggle in `Pop`.
- Dependencies: `fmt`, `math`, shared scheduler/queue primitives and `PriorityParam`.
- Integration role: Modernized priority policy option replacing dependency-tree complexity with urgency/incremental queues.
- Risks: Single-entry `priorityUpdateBuf` only keeps most recent update for one stream; fairness policy intentionally splits bandwidth behavior between incremental/non-incremental but may not match all workloads.
- Study notes: Read `Pop` carefully; it encodes the scheduler’s core QoS policy and round-robin behavior differences by incremental bit.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched_random.go`
- Purpose: Minimal scheduler that ignores stream priorities.
- Important symbols/configuration: `randomWriteScheduler` with control queue (`zero`) and per-stream map; control frames always first.
- Dependencies: `math`, shared queue/scheduler primitives.
- Integration role: Simple fallback/testing-friendly scheduler with low policy overhead.
- Risks: Map iteration order is arbitrary, so fairness/latency can be unstable; no explicit prioritization beyond control-frame precedence.
- Study notes: Good baseline for understanding scheduler contract before reading priority variants.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/writesched_roundrobin.go`
- Purpose: Deterministic round-robin scheduler across open streams, with control-frame precedence.
- Important symbols/configuration: `roundRobinWriteScheduler` ring (`head`, `prev/next`) plus per-stream queue map; `OpenStream`/`CloseStream` maintain circular list.
- Dependencies: `fmt`, `math`, shared queue/scheduler primitives.
- Integration role: Balanced middle-ground scheduler: simpler than priority, fairer than random for active streams.
- Risks: Assumes correct stream lifecycle calls; closed-stream DATA push panics; no application-level priority awareness can hurt important-stream latency.
- Study notes: Compare `Pop` behavior with RFC9218 scheduler to see how policy changes from pure fairness to urgency-based servicing.


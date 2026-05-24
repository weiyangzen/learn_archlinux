# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go

Source group: `group-028093-c783defd3ca1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/transport.go`

- **Purpose**
  - Core HTTP/2 client transport implementation (connection setup, pooling, request/response streaming, flow control, retries, shutdown, tracing).
  - Bridges `net/http.Transport` and `x/net/http2.Transport` via `ConfigureTransports`.

- **Important symbols / configuration**
  - `Transport`: high-level knobs (TLS dialers, header/frame limits, compression, concurrency behavior, idle/read/ping/write timeouts, `CountError` hook).
  - `ClientConn`: per-connection state machine (streams map, flow windows, settings, ping tracking, idle/close lifecycle).
  - `clientStream`: per-request stream state (body write/read, abort/cancel paths, trailer handling).
  - Key control paths: `RoundTripOpt`, `shouldRetryRequest`, `newClientConn`, `readLoop`, `process*Frame` methods.
  - Concurrency controls: `reqHeaderMu` semaphore, `mu` + `wmu` lock ordering, `cond` signaling.
  - Retry policy: retries only for specific connection/stream errors; body replay requires `GetBody` unless body unused.

- **Dependencies**
  - HPACK + framing: `hpack`, `Framer`.
  - Header canonicalization/validation: `httpcommon`, `httpguts`.
  - Network/TLS/idna/httptrace integration: `net`, `tls`, `idna`, `httptrace`.

- **Integration role**
  - Acts as the HTTP/2 client engine behind vendored consumers (here, Buildah dependency tree).
  - Interoperates with `net/http` alt-protocol hooks (`TLSNextProto`, `http.ErrSkipAltProtocol` flow).
  - Exposes `NewClientConn`/state hooks for `net/http` internal client-conn orchestration.

- **Risks / sharp edges**
  - High concurrency complexity (multiple locks, background goroutines, timers) with subtle race/deadlock avoidance patterns.
  - Retry safety depends on request body replayability; can fail post-write.
  - Flow-control and reset/ping heuristics (including gRPC workaround) are non-trivial and easy to regress.
  - Some TODOs note possible indefinite blocking (`transportResponseBody.Close` waiting on `wmu`).

- **Study notes**
  - Trace request lifecycle: `RoundTripOpt -> GetClientConn -> cc.roundTrip -> writeRequest -> readLoop callbacks`.
  - Read settings/goaway/reset handling together to understand reuse/dead-conn decisions.
  - Focus on lock-order comments (`wmu` before `mu`) and `cond.Broadcast` sites.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/unencrypted.go`

- **Purpose**
  - Safe helper for unencrypted HTTP/2 handoff through `TLSNextProto` plumbing, using sentinel protocol key.

- **Important symbols / configuration**
  - `nextProtoUnencryptedHTTP2 = "unencrypted_http2"`.
  - `unencryptedNetConnFromTLSConn(*tls.Conn)` unwraps a specially wrapped `net.Conn` via `UnencryptedNetConn()` interface.

- **Dependencies**
  - `crypto/tls`, `net`, `errors`.

- **Integration role**
  - Used by `transport.go` during `"http"` (non-TLS) HTTP/2 upgrade handoff path.

- **Risks**
  - Fails hard if wrapper contract is violated (prevents accidental plaintext downgrade misuse).
  - Security-sensitive boundary; correctness relies on caller constructing the expected wrapped connection.

- **Study notes**
  - Read alongside `configureTransports` and `TLSNextProto[nextProtoUnencryptedHTTP2]` in `transport.go`.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/write.go`

- **Purpose**
  - Defines frame writer primitives used by server-side write scheduling; encapsulates how specific HTTP/2 frames are serialized.

- **Important symbols / configuration**
  - Interfaces: `writeFramer`, `writeContext`.
  - Frame writers: `writeData`, `writeResHeaders`, `writePushPromise`, `writeSettings`, `writeGoAway`, `writeWindowUpdate`, etc.
  - `splitHeaderBlock`: fragments HPACK blocks into HEADERS/CONTINUATION frames (16KB chunks).
  - `encodeHeaders`: canonicalizes/lowercases/filters headers for wire safety.

- **Dependencies**
  - `hpack`, `httpcommon`, `httpguts`, `net/http`, `net/url`.

- **Integration role**
  - Scheduler enqueues `FrameWriteRequest{write: ...}` values; these writers execute against `serverConn`’s framer/encoder context.

- **Risks**
  - Some invariants enforced with panics (nil writer, empty HPACK block in unexpected paths).
  - Invalid headers are silently skipped rather than surfaced.
  - Fixed 16KB fragmentation is conservative but not adaptive to peer max frame size.

- **Study notes**
  - Pair this with `writesched.go` to see enqueue vs execution separation.
  - Track which writers can end stream via `writeEndsStream`.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched.go`

- **Purpose**
  - Scheduler abstraction and shared queue/request mechanics for outbound frame ordering.

- **Important symbols / configuration**
  - `WriteScheduler` interface (`OpenStream`, `CloseStream`, `AdjustStream`, `Push`, `Pop`).
  - `FrameWriteRequest`: wraps frame writer + stream + completion channel.
  - `FrameWriteRequest.Consume`: splits DATA frames based on stream/window/frame limits.
  - `writeQueue`: two-stage queue (`currQueue`/`nextQueue`) optimized for push/shift.
  - `writeQueuePool`: queue reuse.

- **Dependencies**
  - Minimal (`fmt`), plus internal types (`stream`, flow state).

- **Integration role**
  - Base contract used by multiple concrete schedulers (priority/random/round-robin).

- **Risks**
  - API misuse can panic (invalid stream lifecycle, unbuffered `done` channel).
  - Correctness depends on proper flow accounting when splitting DATA frames.

- **Study notes**
  - Understand `Consume` first; it’s the key backpressure/fragmentation primitive reused by all schedulers.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched_priority_rfc7540.go`

- **Purpose**
  - RFC 7540 dependency-tree-based priority scheduler (deprecated but still present).

- **Important symbols / configuration**
  - `PriorityWriteSchedulerConfig`: closed/idle-node retention and out-of-order write throttling.
  - `priorityNodeRFC7540`: tree node with queue, weight, subtree byte accounting, parent/kids links.
  - `walkReadyInOrder`: traverses tree in weighted priority order.
  - `priorityWriteSchedulerRFC7540.Pop`: selects next frame with optional throttle behavior.

- **Dependencies**
  - `sort`, `math`, `fmt`.

- **Integration role**
  - Alternative `WriteScheduler` implementation for legacy RFC 7540 prioritization semantics.

- **Risks**
  - Explicitly deprecated due known bugs/perf issues and RFC 9113 deprecation of RFC 7540 priorities.
  - Complex tree mutation/reparenting logic is error-prone.
  - Float-based ordering heuristics can produce subtle fairness behavior.

- **Study notes**
  - Read `AdjustStream` carefully (exclusive dependencies and cycle handling).
  - Compare against RFC 9218 scheduler to see model shift from tree to urgency/incremental.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go`

- **Purpose**
  - RFC 9218 priority scheduler using urgency (`u`) + incremental (`i`) buckets.

- **Important symbols / configuration**
  - `heads [8][2]*writeQueue`: per-priority circular queue heads (`u=0..7`, `i=false/true`).
  - `streams map[uint32]streamMetadata`: stream -> queue + priority.
  - `priorityUpdateBuf`: stores latest PRIORITY_UPDATE for unopened stream.

- **Dependencies**
  - `fmt`, `math`.

- **Integration role**
  - Modern priority scheduling strategy replacing dependency-tree complexity.

- **Risks**
  - Ring list manipulations require strict pointer correctness.
  - Assumes valid urgency/index values in `PriorityParam` (validation must happen upstream).
  - Buffered single-entry PRIORITY_UPDATE keeps only most recent unopened-stream update.

- **Study notes**
  - `Pop` behavior: control frames first, then lowest urgency; toggles incremental preference to approximate 50/50 sharing at same urgency.
  - Incremental streams round-robin; non-incremental streams are drained more aggressively.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched_random.go`

- **Purpose**
  - Simple scheduler ignoring HTTP/2 priorities; control frames first, then arbitrary ready stream.

- **Important symbols / configuration**
  - `randomWriteScheduler` with `zero` queue (control) and `sq` map (per-stream queues).
  - `Pop` iterates map and consumes first consumable stream frame.

- **Dependencies**
  - `math`.

- **Integration role**
  - Minimal fallback/testing-style scheduler implementation.

- **Risks**
  - Map iteration order is non-deterministic; fairness/latency characteristics can vary run-to-run.
  - No priority semantics.

- **Study notes**
  - Useful baseline for contrasting with round-robin and priority schedulers.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/writesched_roundrobin.go`

- **Purpose**
  - Deterministic round-robin scheduler across open streams, still prioritizing control frames.

- **Important symbols / configuration**
  - `roundRobinWriteScheduler`: `control` queue + stream ring via `head`.
  - `OpenStream`/`CloseStream` maintain circular linked list.
  - `Pop` cycles streams, consuming first writable frame.

- **Dependencies**
  - `fmt`, `math`.

- **Integration role**
  - Balanced, simpler multi-stream scheduling option without RFC priority semantics.

- **Risks**
  - Ignores urgency/weight; high-priority traffic may wait behind bulk streams.
  - Requires correct open/close tracking to avoid stale queues in ring.

- **Study notes**
  - Good mental model/reference for queue mechanics before reading RFC 7540/9218 schedulers.


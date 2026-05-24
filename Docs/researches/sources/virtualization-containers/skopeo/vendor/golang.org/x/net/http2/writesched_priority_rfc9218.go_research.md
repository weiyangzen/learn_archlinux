# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/writesched_priority_rfc9218.go

Source group: `group-037613-3c24da4ba884`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `transport.go`
- **Purpose:** Core legacy HTTP/2 client transport implementation (connection lifecycle, stream lifecycle, frame I/O, retries/abort semantics, flow control, response decoding).
- **Important symbols/config:**
  - Constants: `transportDefaultConnFlow`, `transportDefaultStreamFlow`, `initialMaxConcurrentStreams`, `defaultMaxConcurrentStreams`.
  - Types: `ClientConn`, `clientStream`, `transportResponseBody`, `gzipReader`, `noDialH2RoundTripper`.
  - Key methods: `newClientConn`, `internalRoundTrip`, `writeRequest`, `writeRequestBody`, `readLoop`, `process*` frame handlers, `shutdown`, `sendGoAway`.
  - Concurrency controls: `mu`, `wmu`, `cond`, `reqHeaderMu`, `seenSettingsChan`, `pendingResets`.
- **Dependencies:** `hpack`, `httpcommon`, `httptrace`, `httpguts`, `crypto/tls`, `net/http`, frame types/framer in same package.
- **Integration role:** Implements actual HTTP/2 client behavior for non-wrapper builds and for explicit pool/client-conn paths; used by `Transport.RoundTripOpt` and connection pool logic.
- **Risks/edge cases:**
  - Complex lock ordering (`reqHeaderMu` → `mu`/`wmu`) and goroutine coordination can deadlock/regress if modified.
  - Retry/cancel semantics around body close and stream reset are subtle; easy to break idempotency guarantees.
  - Flow-control accounting (`inflow/outflow`, window updates, `pendingResets`) must stay balanced.
  - `gzipReader` enforces non-concurrent reads; misuse surfaces `errConcurrentReadOnResBody`.
- **Study notes:** Read in sequence: connection setup (`newClientConn`) → request path (`internalRoundTrip`/`writeRequest`) → frame read loop (`processHeaders`/`processData`/`processSettings`) → cleanup (`cleanupWriteRequest`, `forgetStreamID`).

---

### `transport_common.go`
- **Purpose:** Shared public API surface and common transport logic (`Transport` struct, retry loop, dialing, authority normalization).
- **Important symbols/config:**
  - Public config knobs: `DialTLSContext`, `ConnPool`, `StrictMaxConcurrentStreams`, `IdleConnTimeout`, `ReadIdleTimeout`, `PingTimeout`, `WriteByteTimeout`, `CountError`.
  - `roundTripViaPool` retry loop with exponential backoff/jitter (up to 6 retries).
  - `shouldRetryRequest`/`canRetryError` body replay policy.
- **Dependencies:** `idna` for host normalization, `net/http`, TLS dialer, atomic reuse tracking on `ClientConn`.
- **Integration role:** Bridges caller-facing `Transport` API to either pool-based `ClientConn` round trips or wrapper path depending on build variant.
- **Risks/edge cases:**
  - Retry safety depends on request body replayability (`GetBody`) and error classification.
  - ALPN enforcement in `dialTLS` can fail with custom dialers/misconfigured TLS.
  - `OnlyCachedConn` comment notes historical breakage; behavior may surprise consumers.
- **Study notes:** This file is the best entry point for understanding configuration semantics before diving into `transport.go`/`transport_wrap.go`.

---

### `transport_wrap.go`
- **Purpose:** Go 1.27+ wrapper mode that integrates `x/net/http2.Transport` with native `net/http.Transport` HTTP/2 machinery.
- **Important symbols/config:**
  - Build tag: `go1.27 && !http2legacy`.
  - `transportConfig` adapter exposes settings to `http.Transport.RegisterProtocol("http/2", ...)`.
  - `ExternalRoundTrip()` selects whether x/net handles full round trip (`ConnPool` present) vs net/http-managed path.
  - Context keys: `http2TransportContextKey` and `netConnContextKey` for dial and `NewClientConn` handoff.
  - Wrapper `ClientConn` tracks state counters (`reserved`, `starting`, `pending`, `maxConcurrent`).
- **Dependencies:** `net/http` new `HTTP2Config`/`ClientConn` APIs, `slices`, context-based hooks.
- **Integration role:** Compatibility layer preserving x/net API while delegating most transport behavior to stdlib HTTP/2 when available.
- **Risks/edge cases:**
  - Context-key handoff is non-obvious; wrong context drops custom dial behavior.
  - State fields are partially inferred/racy (`Available()+InFlight()`), acceptable but approximate.
  - Panics if `RegisterProtocol` handshake contract with `net/http` changes.
- **Study notes:** Compare with `transport.go` to see the architecture shift: legacy custom framing vs wrapper delegation.

---

### `unencrypted.go`
- **Purpose:** Safe extraction of raw unencrypted `net.Conn` from a TLS wrapper used in h2c-like handoff paths.
- **Important symbols/config:** `nextProtoUnencryptedHTTP2`, `unencryptedNetConnFromTLSConn`.
- **Dependencies:** `tls.Conn.NetConn()` plus a private `UnencryptedNetConn()` interface contract.
- **Integration role:** Used by legacy `configureTransports` TLSNextProto hook when passing non-TLS HTTP/2 connections through TLS-shaped APIs.
- **Risks/edge cases:** Fails closed with explicit error if wrapper type contract isn’t met, preventing accidental plaintext downgrade.
- **Study notes:** Small but security-relevant glue code; important for transport upgrade/handoff correctness.

---

### `write.go`
- **Purpose:** Frame writer primitives and header/trailer encoding helpers for server-side write scheduler pipeline.
- **Important symbols/config:**
  - Interfaces: `writeFramer`, `writeContext`.
  - Frame writers: `writeData`, `writeResHeaders`, `writePushPromise`, `writeWindowUpdate`, `writeSettings`, `writeGoAway`, ping/ack writers.
  - Helpers: `splitHeaderBlock` (16KB fragmentation), `encodeHeaders`.
- **Dependencies:** `Framer`, `hpack`, `httpcommon`, `httpguts`, HTTP header validation utilities.
- **Integration role:** Produces concrete write operations consumed by schedulers in `writesched*.go`.
- **Risks/edge cases:**
  - Header filtering silently drops invalid names/values; behavior is permissive, not hard-fail.
  - `splitHeaderBlock` fixed 16KB uses conservative size rather than peer max, trading simplicity for possible extra frames.
- **Study notes:** Focus on how `writeResHeaders` and `writePushPromise` construct HPACK blocks; these dominate header-path behavior.

---

### `writesched.go`
- **Purpose:** Core queueing primitives and `FrameWriteRequest` mechanics used by all write scheduler implementations.
- **Important symbols/config:**
  - `FrameWriteRequest` (`StreamID`, `DataSize`, `Consume`, `replyToWriter`).
  - `writeQueue` two-stage queue (`currQueue`/`nextQueue`) and `consume`.
  - `writeQueuePool` reuse to reduce allocations.
- **Dependencies:** `writeData`, stream flow-control state.
- **Integration role:** Shared scheduling substrate for random/round-robin/priority schedulers.
- **Risks/edge cases:**
  - `Consume` mutates stream flow tokens; misuse can desync flow accounting.
  - `replyToWriter` panics if `done` channel isn’t properly buffered.
- **Study notes:** Understand this file before any specific scheduler; it defines frame splitting/backpressure semantics.

---

### `writesched_common.go`
- **Purpose:** Common scheduler interface definitions (`WriteScheduler`, `OpenStreamOptions`).
- **Important symbols/config:** Contract for `OpenStream`, `CloseStream`, `AdjustStream`, `Push`, `Pop`; notes deprecation of user-provided schedulers.
- **Dependencies:** `PriorityParam`, `FrameWriteRequest`.
- **Integration role:** Abstraction boundary allowing different scheduling algorithms to plug into server connection writer.
- **Risks/edge cases:** Interface permits calls on idle/closed streams in specific cases (notably priority updates); implementations must tolerate that.
- **Study notes:** Use as behavioral spec when comparing scheduler files.

---

### `writesched_priority_rfc7540.go`
- **Purpose:** Legacy tree-based priority scheduler implementing RFC 7540 dependency/weight model.
- **Important symbols/config:**
  - `PriorityWriteSchedulerConfig` (`MaxClosedNodesInTree`, `MaxIdleNodesInTree`, `ThrottleOutOfOrderWrites`).
  - Tree node model: `priorityNodeRFC7540` with parent/kids links and weighted subtree byte accounting.
  - Core traversal: `walkReadyInOrder`; selection via `sortPriorityNodeSiblingsRFC7540`.
- **Dependencies:** `writeQueue`, `PriorityParam`, stream lifecycle events.
- **Integration role:** One selectable scheduler implementation for server writes (deprecated path).
- **Risks/edge cases:**
  - Complex tree mutation logic for reprioritization/exclusive dependencies.
  - Known bugs/perf issues noted in deprecation text; RFC 7540 prioritization itself deprecated by RFC 9113.
- **Study notes:** Good for protocol-history understanding; less suitable for new behavior changes.

---

### `writesched_priority_rfc9218.go`
- **Purpose:** Priority scheduler aligned with RFC 9218 urgency/incremental model.
- **Important symbols/config:**
  - `heads [8][2]*writeQueue` buckets by urgency (`u=0..7`) and incremental flag.
  - `priorityUpdateBuf` stores latest PRIORITY_UPDATE for unopened stream.
  - `prioritizeIncremental` toggles to split bandwidth between incremental and non-incremental at same urgency.
- **Dependencies:** `PriorityParam` fields (`urgency`, `incremental`), queue pool/ring structures.
- **Integration role:** Modernized prioritization strategy replacing tree complexity with urgency classes.
- **Risks/edge cases:**
  - Priority update buffering keeps only most recent pending update per one stream ID.
  - Non-incremental path intentionally avoids round-robin completion fairness; could starve peers within same bucket in some traffic shapes.
- **Study notes:** Compare `Pop()` behavior with round-robin/random to understand latency-vs-throughput tradeoffs.

---

### `writesched_random.go`
- **Purpose:** Simple scheduler ignoring priorities; control frames first, then arbitrary stream iteration.
- **Important symbols/config:** `randomWriteScheduler`, `zero` control queue, `sq` map of per-stream queues.
- **Dependencies:** `writeQueue` primitives.
- **Integration role:** Minimal/deprecated alternative scheduler, mostly useful for testing or very simple policies.
- **Risks/edge cases:**
  - Map iteration order is non-deterministic; write order varies run-to-run.
  - Fairness is weak and unspecified beyond control-frame precedence.
- **Study notes:** Useful baseline when validating behavior differences against prioritized schedulers.

---

### `writesched_roundrobin.go`
- **Purpose:** Scheduler with control-frame priority plus fair round-robin across active streams.
- **Important symbols/config:** `roundRobinWriteScheduler`, circular linked-list of stream queues via `head`.
- **Dependencies:** `writeQueue` consume API.
- **Integration role:** Middle-ground scheduler: deterministic-ish fairness without protocol priority semantics.
- **Risks/edge cases:**
  - Closed/non-open stream DATA push panics (guard against invalid caller behavior).
  - No priority handling; may underperform for workloads expecting urgency differentiation.
- **Study notes:** Easiest scheduler to reason about for fairness and starvation debugging.


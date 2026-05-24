# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stream_interfaces.go

Source group: `group-037682-f3c12ba5ac31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/server.go`
- **Purpose:** Core server runtime for grpc-go: server construction, option wiring, service registration, listener accept loop, transport lifecycle, stream dispatch, unary/stream RPC execution, metadata helpers, and shutdown semantics.
- **Important symbols/config:**
  - `Server`, `serverOptions`, `defaultServerOptions`, `ServerOption` family (`MaxRecvMsgSize`, `Creds`, `KeepaliveParams`, interceptors, workers, etc.).
  - Service model: `ServiceDesc`, `MethodDesc`, internal `serviceInfo`, `RegisterService`, `GetServiceInfo`.
  - Connection/stream handling: `Serve`, `ServeHTTP`, `handleRawConn`, `newHTTP2Transport`, `serveStreams`, `handleStream`.
  - RPC execution paths: `processUnaryRPC`, `processStreamingRPC`, interceptor chaining helpers.
  - Shutdown: `Stop`, `GracefulStop`, `stop`, drain/close listener+transport helpers, `WaitForHandlers`.
  - Context metadata APIs: `SetHeader`, `SendHeader`, `SetTrailer`, `SetSendCompressor`, `Method`.
- **Dependencies:** Heavy coupling to grpc internals (`transport`, `stats`, `channelz`, `binarylog`, `grpcsync`, `envconfig`, `grpcutil`, codecs/compression, keepalive, metadata/peer/status`).
- **Integration role:** This is the server-side control plane and data plane entry point; generated service registrations and runtime transports converge here.
- **Risks/edge cases:**
  - Several options panic on duplicate set (`UnaryInterceptor`, `StreamInterceptor`, `InTapHandle`).
  - `RegisterService` after serving or duplicate service triggers `Fatalf` (process exit behavior).
  - `ServeHTTP` path has feature/perf differences from grpc-go native HTTP/2 transport.
  - Strict path checking behavior can be relaxed by env var; security implications are explicitly noted.
  - Shutdown behavior depends on `WaitForHandlers` and graceful vs immediate stop; handlers may outlive connection close.
- **Study notes:** Focus first on `Serve -> handleRawConn -> serveStreams -> handleStream -> process*RPC`; then trace how options alter transport config and shutdown behavior.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/service_config.go`
- **Purpose:** Parse JSON service config into grpc-go native `ServiceConfig`, including LB policy/config, per-method behavior, retries, throttling, and health-check config.
- **Important symbols/config:**
  - `ServiceConfig` (deprecated externally but internally used), `MethodConfig` alias.
  - JSON adapters: `jsonSC`, `jsonMC`, `jsonRetryPolicy`, `jsonName`.
  - `parseServiceConfig`, `convertRetryPolicy`, `isValidRetryPolicy`.
  - Helpers: `getMaxSize`, `equalServiceConfig` (test utility through `internal` hook).
- **Dependencies:** `serviceconfig` package, balancer registry (`pickfirst` fallback), `gracefulswitch.ParseConfig`, internal retry/serviceconfig types, status codes.
- **Integration role:** Bridges resolver-delivered service config JSON into runtime policy consumed by client call path (timeouts, wait-for-ready, retryability, message limits, LB selection).
- **Risks/edge cases:**
  - Strict validation rejects malformed names, duplicate method paths, invalid retry throttle ranges.
  - Retry `MaxAttempts` clamped by caller-supplied `maxAttempts`; effective behavior may differ from raw JSON.
  - Legacy `loadBalancingPolicy` falls back to `pick_first` if unknown.
- **Study notes:** Read in tandem with client stream creation (`stream.go`) to see where `MethodConfig` and retry policy are applied.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stream.go`
- **Purpose:** Client and server streaming runtime implementation: stream creation, retries, message send/recv, compression/decompression, metadata/tracing/stats/binary logs, and stream finalization.
- **Important symbols/config:**
  - API surfaces: `ClientStream`, `ServerStream`, `StreamDesc`, `NewStream`, `NewClientStream`.
  - Client internals: `clientStream`, `csAttempt`, retry orchestration (`withRetry`, `retryLocked`, `shouldRetry`, replay buffer).
  - Server internals: `serverStream` send/recv and cardinality enforcement.
  - Non-retry internal path: `newNonRetryClientStream`, `addrConnStream`.
  - Message pipeline: `prepareMsg`, payload limits (`maxSend/ReceiveMessageSize`), compressor negotiation.
- **Dependencies:** Balancer picker, transport streams, resolver config selector, service config/retry policy, channelz, binarylog, stats, tracing, metadata validation, compression registry.
- **Integration role:** Data-path execution engine under generated stubs and server handlers; enforces call semantics, retries, and observability hooks.
- **Risks/edge cases:**
  - Resource leak risk if caller does not drain/cancel/close stream as documented.
  - Concurrency rules are strict (single goroutine for `SendMsg` and for `RecvMsg` respectively).
  - Retry behavior depends on trailers-only status, retryable codes, throttling, pushback header, and buffer limits.
  - Cardinality violations are explicitly converted to internal errors for unary/non-streaming expectations.
- **Study notes:** Follow `newClientStreamWithParams` and `csAttempt.newStream/getTransport` first; then inspect `SendMsg/RecvMsg` and `finish()` paths for lifecycle correctness.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stream_interfaces.go`
- **Purpose:** Generic typed stream interfaces and adapters used by generated code (Go generics API for server/client/bidi/client-streaming/server-streaming).
- **Important symbols/config:**
  - Interfaces: `ServerStreamingClient`, `ServerStreamingServer`, `ClientStreamingClient`, `ClientStreamingServer`, `BidiStreamingClient`, `BidiStreamingServer`.
  - Adapters: `GenericClientStream[Req,Res]`, `GenericServerStream[Req,Res]`.
- **Dependencies:** Builds directly on existing `ClientStream`/`ServerStream` message primitives.
- **Integration role:** Type-safe convenience layer for protoc-generated stubs while reusing underlying untyped stream transport APIs.
- **Risks/edge cases:**
  - Embedding exposes base stream methods; comments warn generated-code usage should stick to intended subset.
  - `CloseAndRecv` ordering semantics matter for client-streaming correctness.
- **Study notes:** Lightweight file; mainly contracts and small wrappers, no transport logic.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/trace.go`
- **Purpose:** Trace abstraction and shared trace utility types, decoupled from concrete trace backend via interfaces.
- **Important symbols/config:**
  - Global `EnableTracing`.
  - Interfaces: `traceEventLog`, `traceLog`.
  - Types: `traceInfo`, `firstLine`, `payload`, `fmtStringer`, `stringer`.
  - Helpers: `methodFamily`, `truncate`.
- **Dependencies:** Standard library only here; concrete backend injected via build-tagged companion files.
- **Integration role:** Used by client/server stream and RPC handlers for per-RPC trace lifecycle and event formatting.
- **Risks/edge cases:**
  - `EnableTracing` should be set before traffic starts (global mutable knob).
  - Payload stringification truncates output (observability tradeoff).
- **Study notes:** Read together with `trace_withtrace.go` and `trace_notrace.go` for full behavior.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/trace_notrace.go`
- **Purpose:** `grpcnotrace` build-tag implementation that stubs tracing to no-op.
- **Important symbols/config:**
  - Build tag: `//go:build grpcnotrace`.
  - `notrace` type implementing `traceLog` with empty methods.
  - `newTrace`, `newTraceContext`, `newTraceEventLog` return no-op/`nil`.
- **Dependencies:** No `x/net/trace`; only stdlib.
- **Integration role:** Compile-time path for smaller binaries and dead code elimination when tracing is undesired.
- **Risks/edge cases:** Any code assuming non-nil event log must already guard checks (server code does).
- **Study notes:** Confirms tracing behavior is fully build-configurable without call-site conditionals.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/trace_withtrace.go`
- **Purpose:** Default tracing backend wiring when `grpcnotrace` is not set.
- **Important symbols/config:**
  - Build tag: `//go:build !grpcnotrace`.
  - Maps constructors to `golang.org/x/net/trace`: `t.New`, `t.NewContext`, `t.NewEventLog`.
- **Dependencies:** `golang.org/x/net/trace`.
- **Integration role:** Provides concrete trace/event objects consumed through abstractions in `trace.go`.
- **Risks/edge cases:** Pulls in `x/net/trace` dependency and associated binary/runtime footprint.
- **Study notes:** Very small adapter; all policy remains in callers.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/version.go`
- **Purpose:** Exposes grpc-go library version constant.
- **Important symbols/config:** `const Version = "1.80.0"`.
- **Dependencies:** None.
- **Integration role:** Reference point for diagnostics, compatibility checks, or build metadata.
- **Risks/edge cases:** Vendored version may diverge from upstream project expectations if mixed with other grpc components.
- **Study notes:** Useful anchor when correlating behavior with upstream release notes/fixes.


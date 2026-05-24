# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stream_interfaces.go

Source group: `group-029191-d6f9c231529f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/server.go`
- **Purpose:** Core gRPC server runtime: option plumbing, service registration, connection accept/transport setup, RPC dispatch (unary/streaming), shutdown semantics, and server-side metadata/compression helpers.
- **Important symbols/config:** `Server`, `serverOptions`, `ServiceDesc`/`serviceInfo`, `NewServer`, `Serve`, `ServeHTTP`, `processUnaryRPC`, `processStreamingRPC`, `Stop`/`GracefulStop`, `SetHeader`/`SendHeader`/`SetTrailer`, `SetSendCompressor`, `validateSendCompressor`.
- **Dependencies:** heavy coupling to `internal/transport` (HTTP/2 stream lifecycle), `credentials`, `encoding`, `metadata`, `status/codes`, `stats`, `binarylog`, `channelz`, `keepalive`, and `envconfig` (`GRPC_GO_EXPERIMENTAL_DISABLE_STRICT_PATH_CHECKING`).
- **Integration role:** This is the server execution backbone used by all registered services in vendored grpc; all containerd gRPC servers indirectly rely on its interceptors, limits, flow control, tracing, and shutdown behavior.
- **Risks/footguns:** several misconfigurations are process-fatal (`logger.Fatalf`, interceptor/tap double-set panics); `ServeHTTP` has feature/perf caveats vs native grpc transport; strict path-check bypass env var weakens request-path validation; default `Stop()` may return before handlers exit unless `WaitForHandlers(true)`; unsupported codec currently falls back to proto with warning.
- **Study notes:** Track call path `Serve` → `handleRawConn` → `newHTTP2Transport` → `serveStreams` → `handleStream` to reason about connection vs stream limits and graceful drain behavior.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/service_config.go`
- **Purpose:** Parses JSON service config into internal `ServiceConfig` (LB policy/config, per-method config, retries, retry throttling, health-check config).
- **Important symbols/config:** `parseServiceConfig`, `jsonSC`/`jsonMC`/`jsonRetryPolicy`, `convertRetryPolicy`, `retryThrottlingPolicy`, `Methods` map keyed by `"/service/method"` or `"/service/"`.
- **Dependencies:** `balancer`, `pickfirst`, `gracefulswitch.ParseConfig`, `internal/serviceconfig`, `codes`, and resolver-facing `serviceconfig.ParseResult`.
- **Integration role:** Feeds client-side behavior (LB, wait-for-ready, timeout, max message sizes, retry policy) used by stream creation/retry logic in `stream.go`.
- **Risks/footguns:** duplicate method names hard-fail; invalid retry throttling hard-fail; fallback silently chooses `pick_first` if configured LB is unknown; `equalServiceConfig` temporarily mutates `rawJSONString` fields (unsafe if shared concurrently).
- **Study notes:** Verify how `defaultMaxCallAttempts` is set elsewhere; retry max attempts are clamped by runtime cap, not solely service config.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stream.go`
- **Purpose:** Core client/server stream mechanics: creation, send/recv framing, retries/transparent retries, metadata/compression handling, stats/tracing/binlog, and non-retry internal streams.
- **Important symbols/config:** `ClientStream`/`ServerStream` interfaces, `newClientStream`, `clientStream`, `csAttempt`, `withRetry`, `shouldRetry`, `newNonRetryClientStream`, `addrConnStream`, `serverStream`, `prepareMsg`.
- **Dependencies:** `transport`, `balancer` picker results, resolver config selector, `serviceconfig.MethodConfig`, compression APIs, `mem.BufferPool`, `stats`, `binarylog`, `channelz`.
- **Integration role:** This is the runtime path for virtually all RPC I/O (generated stubs call into this); it consumes method config from `service_config.go` and server handling from `server.go`.
- **Risks/footguns:** documented leak risk if streams aren’t completed/canceled; strict concurrency requirements (`SendMsg`/`RecvMsg`/`CloseSend`); `CloseSend` hides transport errors by design; retry eligibility is narrow (trailers-only + configured retry codes + throttling); cardinality violations return internal errors.
- **Study notes:** For failures, follow `withRetry` + `shouldRetry` + trailer pushback (`grpc-retry-pushback-ms`) to understand why an RPC did/did not retry.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stream_interfaces.go`
- **Purpose:** Generic typed streaming interfaces and adapters used by generated code (`ServerStreaming*`, `ClientStreaming*`, `BidiStreaming*`).
- **Important symbols/config:** `GenericClientStream[Req,Res]`, `GenericServerStream[Req,Res]`, typed `Send/Recv/CloseAndRecv/SendAndClose` wrappers.
- **Dependencies:** built on legacy `ClientStream`/`ServerStream` methods (`SendMsg`, `RecvMsg`, `CloseSend`).
- **Integration role:** Type-safe facade over untyped stream core in `stream.go`; improves generated API ergonomics without changing transport behavior.
- **Risks/footguns:** wrappers don’t enforce protocol sequencing beyond underlying stream errors; misuse (extra sends/recvs) still fails at runtime.
- **Study notes:** Useful boundary for generated code evolution; runtime semantics are inherited entirely from `stream.go`.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/trace.go`
- **Purpose:** Build-agnostic tracing abstraction and common trace payload formatting/helpers.
- **Important symbols/config:** `EnableTracing`, `traceLog`/`traceEventLog` interfaces, `traceInfo`, `firstLine`, `payload`, `methodFamily`.
- **Dependencies:** standard library only here; concrete trace backend selected by build-tag files.
- **Integration role:** Used by both client (`stream.go`) and server (`server.go`) paths for optional RPC trace instrumentation.
- **Risks/footguns:** tracing can expose message content via `payload.String()` (truncated to 100 chars but still potentially sensitive); tracing should be enabled before RPC traffic starts.
- **Study notes:** `firstLine` mutex protects mutable remote address updates during client picks/retries.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/trace_notrace.go`
- **Purpose:** `grpcnotrace` build variant that no-ops tracing APIs and avoids importing `golang.org/x/net/trace`.
- **Important symbols/config:** `notrace` type and stubs for `newTrace`, `newTraceContext`, `newTraceEventLog`.
- **Dependencies:** none beyond stdlib.
- **Integration role:** Lets binaries strip trace code paths for size wins while keeping call sites unchanged.
- **Risks/footguns:** any observability depending on x/net trace disappears entirely in this build.
- **Study notes:** Behaviorally safe because call sites are interface-based and tolerate nil/no-op event logs.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/trace_withtrace.go`
- **Purpose:** default tracing backend wiring to `golang.org/x/net/trace` when `grpcnotrace` is not set.
- **Important symbols/config:** `newTrace`, `newTraceContext`, `newTraceEventLog` delegating to `trace` package.
- **Dependencies:** `golang.org/x/net/trace`.
- **Integration role:** Complements `trace.go`; provides concrete tracing implementation used by server/client runtime.
- **Risks/footguns:** adds dependency footprint and potential runtime overhead when tracing enabled.
- **Study notes:** Build tags cleanly separate trace/no-trace variants with identical function signatures.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/version.go`
- **Purpose:** Declares vendored gRPC library version.
- **Important symbols/config:** `const Version = "1.81.0"`.
- **Dependencies:** none.
- **Integration role:** Reference point for compatibility/security review of vendored grpc behavior in this repo.
- **Risks/footguns:** stale vendor version can lag fixes/features.
- **Study notes:** Correlate this version with upstream release notes/CVEs when auditing transport/path-validation or retry behavior.


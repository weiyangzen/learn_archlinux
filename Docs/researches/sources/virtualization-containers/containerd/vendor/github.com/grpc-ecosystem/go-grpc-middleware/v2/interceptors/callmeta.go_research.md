# Research: sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/callmeta.go

Source group: `group-028889-6780afb17f00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/callmeta.go`
- Purpose: Builds normalized per-RPC metadata (`CallMeta`) for both client and server interceptors.
- Important symbols/configuration:
  - `CallMeta`: carries `ReqOrNil`, `Typ` (`GRPCType`), `Service`, `Method`, `IsClient`.
  - `splitFullMethodName(fullMethod)`: trims leading `/`, splits on first `/`, falls back to `"unknown"`/`"unknown"` if malformed.
  - `NewClientCallMeta` / `NewServerCallMeta`: infer unary vs stream type and parse method path.
  - `clientStreamType` / `serverStreamType`: map gRPC stream flags to `ClientStream`, `ServerStream`, or `BidiStream`.
  - `FullMethod()`: reassembles `"/service/method"`.
- Dependencies: `fmt`, `strings`, and `google.golang.org/grpc` stream descriptors.
- Integration role: foundational metadata constructor used by interceptor report lifecycle (`newReport(...)` inputs).
- Risks:
  - Malformed method names silently become `"unknown"` labels.
  - `FullMethod()` round-trips only if `Service`/`Method` were parsed as expected.
- Study notes: This file is the package’s call-shape classification and naming boundary; metric/log label quality depends on it.

### `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/client.go`
- Purpose: Client-side unary and streaming interceptors that emit reporting events around call/message lifecycle.
- Important symbols/configuration:
  - `UnaryClientInterceptor(reportable ClientReportable)`: reports send, receive, and final call status.
  - `StreamClientInterceptor(reportable ClientReportable)`: wraps `grpc.ClientStream` with `monitoredClientStream`.
  - `monitoredClientStream.SendMsg/RecvMsg`: per-message timing and error reporting.
  - EOF handling: `RecvMsg` posts `PostCall(nil, ...)` on normal stream end (`io.EOF`), error otherwise.
- Dependencies: `context`, `io`, `time`, `google.golang.org/grpc`, plus local `CallMeta/report/reporter` types.
- Integration role: Plug-in point for observability middleware on gRPC clients; injects context from `ClientReporter`.
- Risks:
  - Unary send/receive durations use `time.Since(callStart)` (not per-op latency), which may surprise metric consumers.
  - Streaming `PostCall` is emitted on terminal `RecvMsg`; unusual stream usage patterns must still drain/close to get final call reporting.
- Study notes: Understand event order differences between unary and stream flows before building metrics dashboards.

### `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/doc.go`
- Purpose: Package-level documentation declaring this as shared internal-style interceptor utilities for higher-level middleware.
- Important symbols/configuration: no runtime symbols; only package comment.
- Dependencies: none beyond package declaration.
- Integration role: Communicates intended usage: common building blocks for logging/metrics middleware.
- Risks: “Internal package” intent is documented but not enforced by Go visibility; external coupling is still technically possible.
- Study notes: Treat as reuse infrastructure, not application-specific logic.

### `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/reporter.go`
- Purpose: Defines reporting contracts, RPC type enums, default code list, and no-op/report helpers.
- Important symbols/configuration:
  - `GRPCType` constants: `Unary`, `ClientStream`, `ServerStream`, `BidiStream`.
  - `AllCodes`: curated list of gRPC status codes for aggregation dimensions.
  - `ClientReportable` / `ServerReportable`: factories returning `(Reporter, context.Context)`.
  - `CommonReportableFunc`: adapter implementing both client/server interfaces.
  - `Reporter` interface: `PostCall`, `PostMsgSend`, `PostMsgReceive`.
  - `NoopReporter`: safe default sink.
  - `report` + `newReport`: binds `CallMeta` and start timestamp.
- Dependencies: `context`, `time`, `google.golang.org/grpc/codes`.
- Integration role: Core abstraction layer separating interceptor mechanics from concrete telemetry/logging backends.
- Risks:
  - `AllCodes` is static; future/new code handling depends on upstream updates.
  - Reporter implementations must be careful about allocations and thread-safety under high call volume.
- Study notes: This file is the contract to implement when adding custom metrics/tracing adapters.

### `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/go-grpc-middleware/v2/interceptors/server.go`
- Purpose: Server-side unary and streaming interceptors that emit receive/send/call events and support context replacement.
- Important symbols/configuration:
  - `UnaryServerInterceptor(reportable ServerReportable)`: reports inbound request, handler result send, and final call.
  - `StreamServerInterceptor(reportable ServerReportable)`: wraps `grpc.ServerStream` in `monitoredServerStream`.
  - `monitoredServerStream.Context()`: returns reporter-provided `newCtx`.
  - `SendMsg` / `RecvMsg`: per-message timing and error reporting.
- Dependencies: `context`, `time`, `google.golang.org/grpc`, local reporter/callmeta utilities.
- Integration role: Server observability insertion point; allows context enrichment (trace IDs, labels, auth metadata propagation).
- Risks:
  - Unary message timings also use elapsed-from-call-start rather than isolated operation latency.
  - Stream `PostCall` runs after handler returns; handler behavior determines when final status is emitted.
- Study notes: Context override via wrapped stream is key for middleware chaining; verify downstream handlers read `Context()` from stream, not stale context.


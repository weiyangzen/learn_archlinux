# Research: sources/virtualization-containers/containerd/internal/cri/instrument/instrumented_service.go

Source group: `group-028460-56002ed51e5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/cri/instrument/instrumented_service.go`

### Purpose
Provides an instrumentation/decorator layer over containerd CRI gRPC services. It wraps the underlying CRI implementation to enforce init gating, namespace injection, structured logging, tracing error recording, and gRPC-compatible error conversion before responses leave the server.

### Important symbols and behavior
- `type criService interface`:
  - Extends both CRI service interfaces (`RuntimeServiceServer`, `ImageServiceServer`) plus `IsInitialized()`.
- `type GRPCServices interface`:
  - Union of runtime and image gRPC server interfaces.
- `type instrumentedService struct`:
  - Embeds `UnimplementedRuntimeServiceServer` and `UnimplementedImageServiceServer` for forward compatibility with protobuf service evolution.
  - Holds wrapped implementation `c criService`.
- `NewService(c criService) GRPCServices`:
  - Factory returning the wrapper.
- `checkInitialized()`:
  - Central readiness gate; returns `ErrUnavailable` mapped via `errgrpc.ToGRPCf(...)`.
- Per-RPC pattern:
  1. Check initialization.
  2. Log request context (level varies: `Info/Debug/Trace`).
  3. `defer` post-call logging (success/failure).
  4. Record tracing errors for selected mutating/sensitive RPCs (`span.RecordError(err)`).
  5. Delegate to underlying service, often with `ctrdutil.WithNamespace(ctx)`.
  6. Convert errors with `errgrpc.ToGRPC(err)`.
- Image RPC hardening:
  - `PullImage`, `ListImages`, `ImageStatus`, `RemoveImage` sanitize errors via `ctrdutil.SanitizeError(err)` before logging/returning.
- Streaming RPC:
  - `GetContainerEvents` uses `s.Context()` and forwards to wrapped service.

### Dependencies
- CRI API: `k8s.io/cri-api/pkg/apis/runtime/v1` (service contracts and request/response types).
- containerd error stack:
  - `github.com/containerd/errdefs`
  - `github.com/containerd/errdefs/pkg/errgrpc`
- Logging: `github.com/containerd/log`
- Tracing: `github.com/containerd/containerd/v2/pkg/tracing`
- CRI utilities:
  - `ctrdutil.WithNamespace(ctx)` for namespace scoping.
  - `ctrdutil.SanitizeError(err)` for secret-safe image-path errors.

### Integration role
This file is the boundary adapter between kubelet-facing CRI gRPC endpoints and internal CRI logic. It standardizes observability and error semantics across nearly all RPCs without changing core business logic, and ensures most calls execute inside the expected containerd namespace.

### Risks / caveats
- Inconsistent namespace wrapping:
  - Some methods (`ListMetricDescriptors`, `ListPodSandboxMetrics`, `RuntimeConfig`) pass raw `ctx` instead of `WithNamespace(ctx)`; this may be intentional or an inconsistency to verify.
- Logging sensitivity:
  - Some logs include metadata, filters, commands, and resource objects; could leak operational details if log level/config is broad.
- Deferred logging dereferences:
  - Success paths log fields from `res`; assumes non-nil on nil error (generally valid, but relies on wrapped implementation discipline).
- Tracing coverage is selective:
  - Not all RPCs record `span.RecordError`, so observability consistency is uneven.

### Study notes
- Treat this as a classic Go decorator for cross-cutting concerns on gRPC handlers.
- The init check requirement is explicitly documented and enforced per handler.
- Error pipeline is deliberate: internal error type → optional sanitization → gRPC translation.
- Useful follow-up comparison target: underlying non-instrumented CRI service implementation to confirm intent behind context/namespace differences.


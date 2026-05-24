# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/tap/tap.go

Source group: `group-029260-880d4b275a0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/tap/tap.go`

### Purpose
Defines gRPC-Go transport-layer “tap” types for server-side pre-stream hooks. This is a low-level extension point used before a server stream/RPC is fully created.

### Important symbols / configuration
- `type Info struct`
  - `FullMethodName string`: RPC path (`/package.service/method`).
  - `Header metadata.MD`: incoming metadata headers.
  - Indicates minimal request context available at this stage.
- `type ServerInHandle func(ctx context.Context, info *Info) (context.Context, error)`
  - Called before creating a new server stream.
  - Returning non-nil error rejects stream creation.
  - Error mapping behavior:
    - If returned error is a gRPC status error, that status code/message is used.
    - Otherwise gRPC returns `PermissionDenied` with `err.Error()`.

### Dependencies
- Standard library: `context`.
- gRPC package: `google.golang.org/grpc/metadata` (`metadata.MD` used in `Info.Header`).

### Integration role
- Sits in gRPC transport path (earlier than normal RPC interceptor logic).
- Intended for fast admission decisions (e.g., rate limiting) to avoid allocating full RPC handling resources.
- Vendor location implies containerd is pinned to this gRPC behavior/version rather than dynamically tracking upstream.

### Risks / caveats
- API is explicitly marked **Experimental**; compatibility may change across gRPC versions.
- Runs on per-connection I/O goroutine(s), not per-RPC goroutine:
  - Blocking or heavy logic can stall all RPCs on that connection.
  - gRPC does not invoke this handle concurrently (per docs), so long-running work serially hurts throughput.
- Easy misuse risk: applying business logic here instead of interceptors can create transport-level bottlenecks.

### Study notes
- Treat `ServerInHandle` as a lightweight gate, not a general middleware layer.
- Compare with server interceptors when tracing request lifecycle; tap is pre-stream, interceptor is per-RPC handling stage.
- If auditing performance issues, inspect tap handlers first for blocking I/O or expensive auth/rate checks.


# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/tap/tap.go

Source group: `group-037743-de17286073cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/tap/tap.go`

### Purpose
Defines gRPC-Go transport-layer “tap” API types for server-side pre-stream admission checks. It is explicitly marked **experimental**, so API stability is not guaranteed.

### Important symbols / configuration
- `type Info struct`
  - `FullMethodName string`: RPC method path (`/package.service/method`).
  - `Header metadata.MD`: incoming request metadata headers.
  - Comment notes future extensibility (“TODO: More to be added.”).
- `type ServerInHandle func(ctx context.Context, info *Info) (context.Context, error)`
  - Hook executed **before** a new server stream is created.
  - Returning non-nil `error` rejects stream creation.
  - Error mapping behavior:
    - If error is gRPC status error: preserve its status code/message.
    - Otherwise: mapped to `PermissionDenied` with `err.Error()`.

### Dependencies
- Standard library: `context`
- gRPC package: `google.golang.org/grpc/metadata` (`metadata.MD`)

### Integration role
- Sits at transport admission point, earlier/lower-level than interceptors.
- Intended for cheap early-drop decisions (e.g., rate limiting / fast authorization gate) to avoid allocating full RPC handling resources.
- Runs in per-connection I/O goroutine(s), not per-RPC goroutine, and is documented as non-concurrent per handle invocation path.

### Risks / constraints
- **Performance hazard**: blocking or heavy work here can stall all RPCs on the connection.
- **Behavioral risk**: wrong error typing changes client-visible status (implicit `PermissionDenied` fallback).
- **API churn risk**: experimental package may change/remove interfaces across upgrades.
- **Limited context**: only method name + headers are exposed here; unsuitable for logic needing later RPC lifecycle data.

### Study notes
- Compare with interceptor stages to understand when to use tap vs unary/stream interceptors.
- Trace call sites in vendored gRPC server transport code to see exact invocation timing and error propagation.
- If used for policy enforcement, keep handler deterministic, non-blocking, and minimal allocation.


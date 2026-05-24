# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/tap/tap.go

Source group: `group-035992-cf45aa672491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/tap/tap.go`

**Purpose**
- Defines the experimental `tap` package API for early transport-layer server-side hooks in gRPC-Go.
- Provides a pre-stream admission point (`ServerInHandle`) to decide whether to allow or reject incoming RPC streams before normal RPC handling.

**Important symbols / configuration**
- `type Info struct`
  - `FullMethodName string`: canonical gRPC method path (`/package.service/method`).
  - `Header metadata.MD`: incoming request metadata headers.
  - Designed as an extensible carrier (`TODO: More to be added`).
- `type ServerInHandle func(ctx context.Context, info *Info) (context.Context, error)`
  - Executed before server stream creation.
  - Returning non-nil error rejects stream.
  - Error mapping behavior:
    - If status error: preserves status code/message.
    - Otherwise: coerced to `PermissionDenied` with `err.Error()` message.

**Dependencies**
- Standard library: `context`.
- gRPC dependency: `google.golang.org/grpc/metadata` for metadata map type.
- No local podman-specific dependencies; this is vendored upstream gRPC code.

**Integration role**
- Hook point for low-level admission control (e.g., rate limiting, quick authorization gates) before allocating per-RPC stream resources.
- Sits below interceptor layer; comments explicitly direct general logic to interceptors instead.

**Risks / caveats**
- Marked **EXPERIMENTAL**; API/behavior may change or be removed across gRPC versions.
- Runs on per-connection I/O goroutine(s), not per-RPC worker goroutines:
  - Blocking or heavy logic here can degrade all RPCs on that connection.
  - Designed to be fast and non-blocking.
- Not called concurrently by gRPC for same connection path per comments, which may hide scaling assumptions if reused elsewhere.

**Study notes**
- Treat `tap` as a specialized early-reject mechanism, not a general middleware replacement.
- If auditing behavior, follow call sites where server options register `ServerInHandle` and where transport creates streams.
- When reasoning about auth/rate-limit placement: `tap` = earliest/cheapest gate; interceptors = richer per-RPC context and safer place for heavier work.


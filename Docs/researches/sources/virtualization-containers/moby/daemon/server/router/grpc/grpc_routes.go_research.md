# Research: sources/virtualization-containers/moby/daemon/server/router/grpc/grpc_routes.go

Source group: `group-032652-14529d46b649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/server/router/grpc/backend.go`
- **Purpose**: Defines a minimal abstraction (`Backend`) for components that can register gRPC services onto a shared `*grpc.Server`.
- **Important symbols/configuration**:
  - `type Backend interface { RegisterGRPC(*grpc.Server) }`
- **Dependencies**:
  - `google.golang.org/grpc` (`grpc.Server`)
- **Integration role**:
  - Used by router construction (`NewRouter(backends ...Backend)`) to let multiple subsystems attach gRPC handlers without coupling router code to concrete services.
- **Risks**:
  - Very loose contract: no lifecycle/error return from `RegisterGRPC`, so registration failures must be handled internally or can silently misconfigure service exposure.
- **Study notes**:
  - This file is intentionally tiny; most behavior is delegated to implementations of `Backend`.

### FILE: `sources/virtualization-containers/moby/daemon/server/router/grpc/grpc.go`
- **Purpose**: Implements deprecated `/grpc` HTTP route adapter that boots and exposes a gRPC server (historically for h2c upgrade flow).
- **Important symbols/configuration**:
  - `grpcRouter` fields:
    - `routes []router.Route`
    - `grpcServer *grpc.Server`
    - `h2Server *http2.Server`
  - `NewRouter(backends ...Backend)`:
    - Creates OpenTelemetry tracer provider (`otelutil.NewTracerProvider`)
    - Configures gRPC server options:
      - stats handler: `tracing.ServerStatsHandler(otelgrpc.WithTracerProvider(tp))`
      - unary interceptors: `unaryInterceptor`, `grpcerrors.UnaryServerInterceptor`
      - stream interceptor: `grpcerrors.StreamServerInterceptor`
      - max recv/send sizes from containerd defaults
    - Registers all provided backends via `RegisterGRPC`
    - Adds route `POST /grpc`
  - `unaryInterceptor(...)`:
    - Skips tracing for OTLP trace export method suffix (`...TraceService/Export`) to avoid trace loop
    - Logs errors and, at debug level, prints stack-formatted gRPC error to stderr
- **Dependencies**:
  - Moby router package (`daemon/server/router`)
  - containerd defaults/log
  - BuildKit grpc error/tracing/stack utilities
  - OpenTelemetry gRPC instrumentation
  - `golang.org/x/net/http2`, `google.golang.org/grpc`
- **Integration role**:
  - Bridges daemon HTTP routing layer with gRPC service registrations and telemetry/error middleware.
  - Deprecated path indicates platform migration toward direct HTTP/2 gRPC serving without `/grpc` shim.
- **Risks**:
  - Deprecated surface still active: maintenance burden and potential compatibility drift.
  - `tp, _ := ...` ignores tracer-provider init errors.
  - Error details may leak to stderr in debug mode.
- **Study notes**:
  - Critical behavior is in middleware chain order and the special-case trace-export bypass.

### FILE: `sources/virtualization-containers/moby/daemon/server/router/grpc/grpc_routes.go`
- **Purpose**: Handles `/grpc` route by upgrading/hijacking HTTP connection to `h2c` and handing socket to HTTP/2 server backed by gRPC handler.
- **Important symbols/configuration**:
  - `serveGRPC(...)` checks:
    - `http.Hijacker` support
    - `Upgrade` header exists and equals `"h2c"`
  - On success:
    - hijacks connection
    - writes `101 Switching Protocols` with `Connection: Upgrade` and `Upgrade: h2c`
    - calls `gr.h2Server.ServeConn(conn, &http2.ServeConnOpts{Handler: gr.grpcServer})`
- **Dependencies**:
  - `net/http`, `golang.org/x/net/http2`
  - `github.com/pkg/errors`
- **Integration role**:
  - Runtime bridge from HTTP POST endpoint into long-lived h2c gRPC session handling.
- **Risks**:
  - Manual hijack/upgrade path is sensitive to intermediaries/proxy behavior.
  - Explicit TODO notes uncertainty about writing to `conn` before `ServeConn`; potential protocol edge-case.
  - `conn.Write([]byte{})` ignores returned error and appears to be a no-op.
- **Study notes**:
  - This is legacy transport glue; future removal likely when direct HTTP/2 path fully replaces endpoint.


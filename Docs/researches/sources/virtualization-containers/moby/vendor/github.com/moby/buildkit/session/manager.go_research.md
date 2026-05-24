# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/manager.go

Source group: `group-033599-db0e3263bc12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/context.go`
- **Purpose:** Defines `contextWithCaller`, creating a derived context canceled when either request context ends or caller/session context ends.
- **Important symbols/config:** `context.WithCancelCause`, `context.AfterFunc`, `context.Cause`; fallback cause is `context.Canceled` when caller has no explicit cause.
- **Dependencies:** Go `context` only.
- **Integration role:** Used to bind per-operation contexts to session lifetime (see `client.Context` in `manager.go`), so RPC work aborts when session disappears.
- **Risks:** Cancellation callback is fire-and-forget; no stop function is retained, so lifecycle relies on context completion behavior only.
- **Study notes:** This is a cause-preserving cancellation bridge pattern, not just a plain cancel propagation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/group.go`
- **Purpose:** Provides session-group iteration utilities and `Manager.Any` fallback execution across candidate session IDs.
- **Important symbols/config:** `Group`, `Iterator`, `NewGroup`, `AllSessionIDs`, `Manager.Any`; per-session lookup timeout is `5*time.Second`.
- **Dependencies:** `context`, `time`, `github.com/pkg/errors`, plus `Manager.Get`/`Caller` from same package.
- **Integration role:** Lets higher layers try multiple sessions until one can run callback `f(ctx,id,caller)` successfully.
- **Risks:** `defer cancel(...)` inside loop delays cancel calls until function return (resource/timer retention across iterations). Error semantics are “last error wins,” which can hide earlier failures.
- **Study notes:** Empty string is iterator sentinel; valid session IDs must never be `""`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/grpc.go`
- **Purpose:** Handles raw-conn gRPC serving/client setup and active health monitoring for session transport.
- **Important symbols/config:**  
  - `healthCheckConfig` + `defaultHealthCheckConfig` (`5s` interval, `15s` timeout, failure threshold `2`).  
  - Header override `X-Buildkit-Session-Health-Custom-Timeout` (ms), clamped to at least `1s`, and forces strict thresholds (`1/1`).  
  - `grpcClientConn` enforces single dial via `atomic` counter.  
  - `monitorHealth` uses adaptive timeout: `max(defaultTimeout, 1.5 * lastDuration)`.
- **Dependencies:** gRPC, HTTP/2, containerd defaults (message size limits), BuildKit logging/tracing/grpc error interceptors, OpenTelemetry, `pkg/errors`.
- **Integration role:** Core transport plumbing for `Session.Run` and `Manager.handleConn`; ensures connection is shut down if health checks fail repeatedly.
- **Risks:** Single-connection enforcement can break if client behavior changes to require reconnect/multiple dials. Health checks may still false-fail under heavy load/low bandwidth; thresholds mitigate but do not remove this.
- **Study notes:** Transport is `insecure` because security is expected to be provided by the surrounding channel/session model.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/manager.go`
- **Purpose:** Tracks active sessions and exposes retrieval/dispatch logic for incoming upgraded connections.
- **Important symbols/config:** `Caller` interface, `Manager.sessions` map, `sync.Cond` (`updateCondition`), `HandleHTTPRequest`, `HandleConn`, `Get`, `canonicalHeaders`.
- **Dependencies:** `context`, `net`, `net/http`, `sync`, `strings`, gRPC, `pkg/errors`.
- **Integration role:** Entry point for daemon side of session lifecycle: hijack/upgrade request, build gRPC client over raw conn, register supported methods, and provide callers to other components.
- **Risks:**  
  - `Get` wait-loop depends on condition broadcasts; misuse could cause waits to persist until context cancel.  
  - Header-driven protocol check is strict (`h2c` only).  
  - Response/conn write errors in HTTP upgrade path are not explicitly handled here.
- **Study notes:** Session IDs may contain a prefix (`prefix:id`); `Get` strips prefix for lookup to avoid collisions from vertex-scoped IDs.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/session.go`
- **Purpose:** Defines session object lifecycle on the client/exposing side: create gRPC server, attach services, run over dialed connection, close cleanly.
- **Important symbols/config:**  
  - Session headers: `X-Docker-Expose-Session-Uuid`, `...-Sharedkey`, `...-Grpc-Method`.  
  - `Dialer` contract (`proto`, metadata headers).  
  - `Allow(Attachable)` for feature registration.  
  - `Run` exports all gRPC method URLs via `MethodURL`.
- **Dependencies:** BuildKit identity generation, grpc error interceptors, tracing/OpenTelemetry, gRPC health service.
- **Integration role:** Produces the metadata and long-lived connection that `Manager` consumes; forms the BuildKit session RPC surface between client and daemon.
- **Risks:** `Close` waits on `s.done` while holding mutex; safe in this code path but can increase lock contention. `closed()` depends on `s.ctx`; this field is populated in manager-created client sessions, but `Run` path behavior should be reviewed if `closed()` is ever used there.
- **Study notes:** Health service registration is built-in, enabling `monitorHealth` checks from the peer side.


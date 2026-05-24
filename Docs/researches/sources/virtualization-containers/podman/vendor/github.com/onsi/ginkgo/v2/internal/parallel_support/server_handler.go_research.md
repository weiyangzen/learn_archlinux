# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/server_handler.go

Source group: `group-035393-93963beb2e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/client_server.go`
- Purpose: Defines the transport-agnostic parallel coordination contracts (`Server`, `Client`) and shared wire structs/errors used by both HTTP and RPC backends.
- Important symbols/config:
  - `BeforeSuiteState` carries synchronized-before-suite result payload.
  - `ParallelIndexCounter` wraps counter JSON/RPC payload.
  - `ErrorEarly`, `ErrorGone`, `ErrorFailed` are sentinel coordination states.
  - `POLLING_INTERVAL = 50ms` drives client-side retry cadence.
  - `GINKGO_PARALLEL_PROTOCOL` selects backend (`HTTP` vs default RPC).
- Dependencies: `types` for report/spec state models; `reporters` for reporter injection; stdlib `io/os/time/fmt`.
- Integration role: Factory layer used by parallel test nodes to instantiate matching client/server implementations without changing call sites.
- Risks: Environment-variable protocol mismatch between processes would break connectivity/semantics.
- Study notes: This file is the compatibility seam; all other files implement this contract.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/http_client.go`
- Purpose: HTTP implementation of `Client` for posting events and polling synchronization state.
- Important symbols/config:
  - `post()` JSON-encodes payloads and requires `200 OK`.
  - `poll()` maps HTTP codes: `425 -> ErrorEarly`, `410 -> ErrorGone`, `424 -> ErrorFailed`.
  - Endpoints mirror server handler routes (`/suite-will-begin`, `/before-suite-state`, `/counter`, `/abort`, etc.).
- Dependencies: stdlib `net/http`, `encoding/json`, `time`, plus Ginkgo `types`.
- Integration role: Used by worker processes to stream spec events/output and block until suite-level synchronization points are resolved.
- Risks:
  - `Write()` dereferences `resp.Body` before checking `err`; can panic on request failure.
  - Poll loops have no timeout/cancellation; network stalls can block indefinitely.
  - `Close()` is a no-op; no transport-level cleanup.
- Study notes: Error mapping is central; `ErrorGone` triggers domain-specific Ginkgo errors in synchronized-before-suite and aggregated-report paths.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/http_server.go`
- Purpose: HTTP server transport that exposes `ServerHandler` logic via REST-like endpoints.
- Important symbols/config:
  - Binds to `127.0.0.1:0` (ephemeral local port).
  - `decode()` enforces JSON body decoding for typed endpoints.
  - `handleError()` translates internal sentinels to HTTP status codes.
  - Registers streaming, synchronization, liveness, counter, and abort routes.
- Dependencies: stdlib `net/http`, `net`, `encoding/json`, `io`; Ginkgo `reporters/types`; internal `ServerHandler`.
- Integration role: Primary HTTP coordinator process in parallel runs; receives node events and exposes synchronization state to polling clients.
- Risks:
  - `Start()` ignores `Serve()` errors (silent server failure path).
  - Most handlers do not enforce HTTP method constraints.
  - Shared `outputDestination` writes are delegated; thread-safety depends on writer implementation.
- Study notes: Transport is intentionally thin; business rules live in `ServerHandler`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/rpc_client.go`
- Purpose: net/rpc implementation of `Client` with method names mapped to `ServerHandler` RPC methods.
- Important symbols/config:
  - `Connect()` uses `rpc.DialHTTPPath("tcp", host, "/")`.
  - `poll()` retries on sentinel errors exactly like HTTP client behavior.
  - Calls `Server.*` methods (`SpecSuiteWillBegin`, `BeforeSuiteState`, `Abort`, etc.).
- Dependencies: stdlib `net/rpc`, `time`; Ginkgo `types`.
- Integration role: Default transport when `GINKGO_PARALLEL_PROTOCOL` is not `HTTP`.
- Risks:
  - `Close()` assumes `client.client` is non-nil; caller misuse can panic.
  - `ShouldAbort()` ignores RPC call errors and returns default `false`.
  - Infinite polling without timeout/cancellation.
- Study notes: Semantics are aligned with HTTP client; only wire protocol differs.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/rpc_server.go`
- Purpose: RPC server transport wrapper exposing `ServerHandler` over HTTP-backed net/rpc.
- Important symbols/config:
  - Ephemeral localhost listener.
  - `rpcServer.RegisterName("Server", server.handler)` defines RPC namespace.
- Dependencies: stdlib `net/rpc`, `net/http`, `net`, `io`; Ginkgo `reporters`; internal `ServerHandler`.
- Integration role: Default server backend for parallel coordination and report aggregation.
- Risks:
  - `Start()` ignores `Serve()` errors.
  - No explicit shutdown handshake beyond closing listener.
- Study notes: Minimal adapter; almost all logic is delegated to shared handler.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/internal/parallel_support/server_handler.go`
- Purpose: Core shared state machine for parallel-suite coordination, report aggregation, output forwarding, liveness checks, counter allocation, and abort signaling.
- Important symbols/config:
  - Concurrency controls: `lock` for suite/report state, `counterLock` for atomic counter increments.
  - Lifecycle counters: `numSuiteDidBegins`, `numSuiteDidEnds`.
  - Buffered pre-begin reports: `reportHoldingArea` (replayed once all nodes began).
  - Liveness model: `alives []func() bool` indexed by proc ID.
  - Synchronization state: `beforeSuiteState`, `reportBeforeSuiteState`.
  - Completion signal: `done chan any` closed when all suite-end events arrive.
- Dependencies: stdlib `sync/io/os`; Ginkgo `reporters/types`.
- Integration role: Single source of truth used by both HTTP and RPC transports, ensuring identical behavior across protocols.
- Risks:
  - `procIsAlive()` executes callback while holding `lock`; slow/blocking callback can serialize or deadlock flows.
  - No bounds checks on proc index (`proc-1`) if misused.
  - `ErrorGone` path in aggregated report can occur if nonprimary nodes die before expected end-state count.
- Study notes:
  - `ErrorEarly` means “not ready yet”; callers should poll.
  - `ErrorGone` means required producer disappeared; callers often convert to user-facing Ginkgo errors.
  - Aggregation behavior intentionally emits suite-begin once and combines suite-end reports via `Report.Add()`.


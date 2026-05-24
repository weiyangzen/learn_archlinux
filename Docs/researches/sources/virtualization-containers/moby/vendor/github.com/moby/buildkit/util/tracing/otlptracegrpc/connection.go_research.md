# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/otlptracegrpc/connection.go

Source group: `group-033704-01208c455ba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/otlptracegrpc/client.go`

**Purpose**
- Implements OpenTelemetry `otlptrace.Client` over gRPC for trace export.
- Wraps a `Connection` lifecycle and exposes `Start`, `Stop`, and `UploadTraces`.

**Important symbols / configuration**
- `type client`: holds `connection *Connection`, `lock sync.Mutex`, and `tracesClient coltracepb.TraceServiceClient`.
- `NewClient(cc *grpc.ClientConn)`: constructs `client` and binds connection callback (`handleNewConnection`).
- `handleNewConnection`: atomically swaps `tracesClient` when connection state changes.
- `UploadTraces(...)`:
  - Guards with `connection.Connected()`.
  - Composes cancellation/deadline contexts:
    - stops when exporter is stopped (`ContextWithStop`)
    - hard timeout `30*time.Second`
  - sends `ExportTraceServiceRequest{ResourceSpans: protoSpans}`
  - on error, marks connection disconnected (`SetStateDisconnected`).

**Dependencies**
- Internal: `Connection` from `connection.go`.
- External:
  - `go.opentelemetry.io/otel/exporters/otlp/otlptrace` interface.
  - OTLP protobuf clients (`coltracepb`, `tracepb`).
  - gRPC (`grpc.ClientConn`).
  - `github.com/pkg/errors` for wrapped/stacked errors.

**Integration role**
- Adapter layer between BuildKit/vendor tracing pipeline and OTLP collector gRPC API.
- Delegates reconnection/state to `Connection`; handles per-export RPC invocation and failure signaling.

**Risks**
- `Connected()` is based on last error state, not active transport probing; may be optimistic.
- Fixed 30s export timeout may be too long/short depending on deployment.
- Locking around RPC call serializes concurrent exports through one `tracesClient`.

**Study notes**
- Error model is intentionally stateful: any export failure transitions to disconnected and triggers background reconnect logic in `Connection`.
- Context cancellation causes are explicitly set, useful for diagnosing stop vs deadline behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/otlptracegrpc/connection.go`

**Purpose**
- Manages exporter connection state, stop lifecycle, and background reconnect loop for OTLP gRPC client usage.

**Important symbols / configuration**
- `type Connection`:
  - `lastConnectErrPtr unsafe.Pointer` + `atomic` load/store for connection state (`nil` => connected).
  - channels: `disconnectedCh`, `backgroundConnectionDoneCh`, `stopCh`.
  - callback `newConnectionHandler func(*grpc.ClientConn)` to notify client of usable/unusable conn.
- `StartConnection`:
  - initializes channels, performs initial `connect`, starts `indefiniteBackgroundConnection`.
  - currently always returns `nil` (explicit TODO about init error handling).
- `SetStateDisconnected(err)`:
  - stores last error, non-blocking signal on `disconnectedCh`, invokes handler with `nil`.
- `indefiniteBackgroundConnection`:
  - waits for disconnect signals, attempts `connect`, applies jittered retry sleep.
  - retry base: `defaultConnReattemptPeriod = 10s`; jitter up to 70%.
- `Shutdown`:
  - closes `stopCh`, waits background goroutine completion, closes and nils `cc`.
- Context helpers:
  - `ContextWithMetadata` injects outgoing gRPC metadata if present.
  - `ContextWithStop` merges parent context with stop channel cancellation.

**Dependencies**
- External: `grpc`, `grpc/metadata`, `github.com/pkg/errors`, `sync/atomic`, `unsafe`, `math/rand`, `time`.
- Internal contract: relies on caller-provided `newConnectionHandler` to materialize RPC clients.

**Integration role**
- Shared transport/state primitive used by `client.go`.
- Provides decoupled reconnection signaling so exporter code can stay focused on RPC submission.

**Risks**
- `connect()` currently only calls handler with existing `cc` and always returns `nil`; no real dial/re-dial behavior here.
- `StartConnection` returning `nil` even on initial failure can hide startup issues.
- `metadata` is read-only post-construction but not set in shown constructor; unless set elsewhere, metadata path is effectively inactive.
- Background loop sleeps after each cycle; reconnect responsiveness depends on disconnect signaling timing and retry interval.

**Study notes**
- Connection “health” is represented by `lastConnectErrPtr`, not by gRPC connectivity states.
- Non-blocking send to `disconnectedCh` intentionally coalesces repeated disconnect signals.


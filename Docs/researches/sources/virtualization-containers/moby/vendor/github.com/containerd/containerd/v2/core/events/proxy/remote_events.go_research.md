# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/events/proxy/remote_events.go

Source group: `group-033141-17ffbe0ecdb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/events/proxy/remote_events.go`

**Purpose**
- Provides a transport-agnostic remote implementation of containerd `EventService` by proxying event operations (`Publish`, `Forward`, `Subscribe`) over either gRPC or TTRPC.
- Bridges local `core/events` interfaces to API service clients (`api.EventsClient` / `api.TTRPCEventsClient`).

**Important symbols / configuration**
- `type EventService interface { events.Publisher; events.Forwarder; events.Subscriber }`
  - Unifies the three event capabilities.
- `NewRemoteEvents(client any) EventService`
  - Runtime type-switch factory:
    - accepts concrete API clients or raw connections (`grpc.ClientConnInterface`, `*ttrpc.Client`),
    - wraps them in `grpcEventsProxy` or `ttrpcEventsProxy`,
    - `panic`s with `errdefs.ErrNotImplemented` for unsupported client types.
- `grpcEventsProxy` / `ttrpcEventsProxy`
  - Nearly identical implementations for each transport.
- Serialization and envelope mapping:
  - `typeurl.MarshalAny(event)` for event payload encoding,
  - `typeurl.MarshalProto(...)` for proto form,
  - `protobuf.ToTimestamp` / `FromTimestamp` for timestamp conversion.
- Error normalization:
  - RPC errors mapped via `errgrpc.ToNative(err)` in `Publish`/`Forward`.

**Dependencies**
- Containerd APIs: `api/services/events/v1`, `api/types`, `core/events`.
- Transport libs: `google.golang.org/grpc`, `github.com/containerd/ttrpc`.
- Encoding/proto helpers: `github.com/containerd/typeurl/v2`, `pkg/protobuf`.
- Error layers: `errdefs`, `errgrpc`.

**Integration role**
- Acts as client-side adapter used by components that depend on `events.Publisher/Forwarder/Subscriber` without hardcoding transport.
- Enables same higher-level event logic to work against gRPC or TTRPC backends with minimal call-site branching.

**Risks / edge cases**
- `NewRemoteEvents` uses `panic` on unsupported client type; callers must guarantee valid input type.
- In `Subscribe`, `evq` (event channel) is never closed; consumers relying on channel close for completion may block unless they also watch `errs`/context.
- `session.Recv()` errors are pushed as-is (not normalized with `errgrpc.ToNative` here), so error typing may differ from `Publish`/`Forward`.
- On context cancellation, only non-`context.Canceled` errors are reported; normal cancellation is silent on `errs`.

**Study notes**
- The file is intentionally duplicated across gRPC/TTRPC paths; behavior parity appears deliberate.
- Key behavior to remember: this adapter converts event payload/envelope formats both directions but does not transform topics/filters semantics.
- Useful follow-up: inspect where `Subscribe` consumers handle `evq` vs `errs` to confirm no goroutine/channel lifecycle issues.


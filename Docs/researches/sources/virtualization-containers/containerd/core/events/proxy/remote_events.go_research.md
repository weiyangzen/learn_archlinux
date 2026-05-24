# Research: sources/virtualization-containers/containerd/core/events/proxy/remote_events.go

Source group: `group-028374-036ca10746d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/events/proxy/remote_events.go`

### Purpose
Implements a transport-agnostic **remote events client adapter** for containerd’s events subsystem. It exposes one unified `EventService` interface (`Publisher` + `Forwarder` + `Subscriber`) and backs it with either gRPC or ttrpc clients.

### Important symbols / configuration
- `type EventService interface { events.Publisher; events.Forwarder; events.Subscriber }`
  - Contract expected by callers for publish/forward/subscribe behavior.
- `NewRemoteEvents(client any) EventService`
  - Type-switch factory:
    - accepts `api.EventsClient` / `grpc.ClientConnInterface` for gRPC
    - accepts `api.TTRPCEventsClient` / `*ttrpc.Client` for ttrpc
    - panics with `ErrNotImplemented` wrapping for unsupported types.
- `grpcEventsProxy` and `ttrpcEventsProxy`
  - Parallel implementations with near-identical logic.
- `Publish(...)`
  - Marshals event object via `typeurl.MarshalAny`, then wraps as proto (`typeurl.MarshalProto`) for API request.
- `Forward(...)`
  - Converts internal `events.Envelope` to API `types.Envelope`, including timestamp conversion via `protobuf.ToTimestamp`.
- `Subscribe(...)`
  - Opens stream with filters, launches goroutine to `Recv()` loop, forwards envelopes to channel, reports errors on separate error channel.

### Dependencies
- API/service definitions: `github.com/containerd/containerd/api/services/events/v1`, `github.com/containerd/containerd/api/types`
- Core event abstractions: `github.com/containerd/containerd/v2/core/events`
- Encoding/conversion: `github.com/containerd/typeurl/v2`, `github.com/containerd/containerd/v2/pkg/protobuf`
- Transport clients: `google.golang.org/grpc`, `github.com/containerd/ttrpc`
- Error normalization: `github.com/containerd/errdefs/pkg/errgrpc`, `github.com/containerd/errdefs`

### Integration role
Acts as the bridge between higher-level event logic and remote daemon RPC transports. Callers can depend on `EventService` without branching on gRPC vs ttrpc, while this file handles wire-format marshalling and stream handling.

### Risks / edge cases
- `NewRemoteEvents` uses `panic` for unsupported client types (hard failure path).
- `Subscribe` does not close event channel `evq`; consumers must rely on `errs`/context lifecycle.
- Stream receive errors are passed through directly (not wrapped with `errgrpc.ToNative` in `Subscribe` path), so error shapes may vary.
- Duplicate logic between gRPC and ttrpc proxies increases maintenance drift risk.

### Study notes
- This file is an adapter/facade + factory pattern with transport-specific backends.
- Key behavior to trace next: how callers consume `ch`/`errs` and expected channel-close semantics.
- Useful follow-up comparison: server-side event service implementation to confirm envelope/event typing expectations end-to-end.


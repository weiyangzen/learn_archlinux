# Research: sources/virtualization-containers/containerd/plugins/services/events/service.go

Source group: `group-028590-bcba4feaa77a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/services/events/service.go`

### Purpose
Implements the containerd **events service plugin** for gRPC (and wires TTRPC registration through a companion service). It adapts API requests to the core `exchange.Exchange` event bus for publish, forward, and subscribe behavior.

### Important symbols / configuration
- `init()` + `registry.Register(...)`: registers plugin as `plugins.GRPCPlugin` with ID `"events"`, requiring `plugins.EventPlugin`.
- `InitFn`: resolves `plugins.EventPlugin` instance `"exchange"` and constructs service via `NewService(...)`.
- `type service`: holds:
  - `events *exchange.Exchange` (core bus)
  - `ttService *ttrpcService` (TTRPC adapter)
  - `api.UnimplementedEventsServer` (forward-compat for gRPC interface)
- RPC methods:
  - `Publish(...)` -> `events.Publish(...)`
  - `Forward(...)` -> `events.Forward(...)`
  - `Subscribe(...)` -> stream from `events.Subscribe(...)`
- Helpers:
  - `toProto(...)` marshals internal envelope to API type (notably `typeurl.MarshalProto(env.Event)`).
  - `fromProto(...)` converts API envelope to internal envelope.
- `empty` singleton `*ptypes.Empty` reused for successful unary responses.

### Dependencies
- API/proto layers: `api/services/events/v1`, `api/types`, protobuf timestamp helpers.
- Transport: `grpc`, `ttrpc`.
- Error translation: `errgrpc.ToGRPC`.
- Core event system: `core/events`, `core/events/exchange`.
- Type marshaling: `typeurl/v2`.

### Integration role
Acts as boundary glue between RPC clients and containerd’s in-process event exchange:
- Plugin lifecycle integration (`registry`/`plugin` APIs).
- gRPC server registration (`Register`).
- TTRPC service registration delegated to `ttService` (`RegisterTTRPC`).
- Streaming subscription loop bridges exchange channels to gRPC stream sends.

### Risks / edge cases
- `Subscribe` loop assumes channel semantics from `exchange.Subscribe`; if channels close unexpectedly, zero values could propagate unless upstream guarantees behavior.
- `srv.Send` failure aborts subscription immediately.
- Envelope event marshaling in `toProto` depends on `typeurl` compatibility of event payload type.
- Uses gRPC error mapping for core errors; transport-specific semantics rely on `errgrpc`.

### Study notes
- This file is the main control point for event RPC behavior and plugin wiring.
- Compare `fromProto`/`fromTProto` symmetry with TTRPC path for consistency.
- Follow `exchange.Exchange` implementation to understand filter semantics, channel closure, and backpressure behavior.

---

## FILE: `sources/virtualization-containers/containerd/plugins/services/events/ttrpc.go`

### Purpose
Implements the **TTRPC-side forward path** for events, reusing the same exchange backend used by the gRPC service.

### Important symbols / configuration
- `type ttrpcService struct { events *exchange.Exchange }`
- `Forward(...)`: converts request envelope (`fromTProto`) then calls `events.Forward(...)`; maps errors via `errgrpc.ToGRPC`.
- `fromTProto(...)`: timestamp/namespace/topic/event conversion from API envelope to internal `events.Envelope`.

### Dependencies
- TTRPC events API: `api/services/ttrpc/events/v1`.
- Shared envelope type: `api/types`.
- Core exchange/events + protobuf timestamp conversion.
- `errgrpc` for error normalization.

### Integration role
Serves as the lightweight transport adapter registered by `service.RegisterTTRPC(...)` in `service.go`, enabling TTRPC clients to inject forwarded events into the same exchange pipeline.

### Risks / edge cases
- Only `Forward` is implemented here; capability parity with gRPC is intentionally limited and depends on broader design.
- Same envelope conversion assumptions as gRPC path (timestamp/event payload validity).
- Error mapping still uses gRPC-style conversion utility in TTRPC context; behavior depends on shared errdefs conventions.

### Study notes
- This file is intentionally minimal; most behavior lives in `exchange.Exchange`.
- Useful to verify why TTRPC exposes only forwarding (not publish/subscribe) by checking API definitions and caller paths.


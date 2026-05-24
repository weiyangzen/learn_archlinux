# Research: sources/virtualization-containers/containerd/core/introspection/proxy/remote.go

Source group: `group-028383-68c8a33eb166`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/introspection/proxy/remote.go`

### Purpose
Implements a client-side proxy (`introspectionRemote`) that satisfies `core/introspection.Service` by forwarding calls to containerd introspection RPC APIs, normalizing both gRPC and TTRPC clients behind one interface.

### Important symbols / configuration
- `NewIntrospectionProxy(client any) introspection.Service`
  - Type-switch adapter factory.
  - Accepts:
    - `api.IntrospectionClient` (gRPC generated client)
    - `api.TTRPCIntrospectionService`
    - `grpc.ClientConnInterface`
    - `*ttrpc.Client`
  - Panics on unsupported type with `errdefs.ErrNotImplemented` wrapped.
- `introspectionRemote`
  - Field: `client api.TTRPCIntrospectionService` (chosen as common call shape).
  - Methods:
    - `Plugins(ctx, filters...)`
    - `Server(ctx)`
    - `PluginInfo(ctx, pluginType, id, options)`
- `convertIntrospection`
  - Small adapter wrapping `api.IntrospectionClient` to satisfy `api.TTRPCIntrospectionService` method set.
- Option marshaling:
  - `PluginInfo` uses `typeurl.MarshalAnyToProto(options)` into `*anypb.Any`.

### Dependencies
- RPC/API: `api/services/introspection/v1`, `grpc`, `ttrpc`, protobuf `emptypb`, `anypb`.
- Error mapping: `errgrpc.ToNative`, `errdefs`.
- Logging: `github.com/containerd/log`.
- Type packing: `github.com/containerd/typeurl/v2`.

### Integration role
- Acts as the boundary layer from internal `introspection.Service` calls to transport-specific RPC clients.
- Ensures callers can pass different client types without caring about protocol details.
- Converts transport errors to native containerd error types (`errgrpc.ToNative`) for consistent upstream handling.

### Risks / edge cases
- `panic` on unsupported client type in `NewIntrospectionProxy` can crash process if caller misconfigures dependency injection.
- `PluginInfo` marshaling failure for `options` returns wrapped error; option type compatibility is runtime-checked.
- Only `Plugins` emits debug logging; `Server`/`PluginInfo` are silent (observability inconsistency).
- `PluginInfo` returns converted RPC error but does not add extra context (limited diagnostics).

### Study notes
- Pattern: unify heterogeneous clients by targeting the narrower/common interface (`TTRPCIntrospectionService`) plus an adapter.
- Error normalization (`errgrpc.ToNative`) is central to cross-transport behavior consistency.
- `typeurl` + `Any` indicates plugin-specific options are intentionally extensible and loosely coupled at compile time.


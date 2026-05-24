# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/introspection/proxy/remote.go

Source group: `group-033147-ee8b844d7cdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/introspection/proxy/remote.go`

### Purpose
Implements a remote-backed `introspection.Service` adapter for containerd introspection APIs. It normalizes multiple client transport types (gRPC and TTRPC) into one service interface and converts transport-layer errors into native containerd error definitions.

### Important symbols / configuration
- `NewIntrospectionProxy(client any) introspection.Service`
  - Type-switch factory for supported client types:
    - `api.IntrospectionClient` (gRPC-generated client)
    - `api.TTRPCIntrospectionService`
    - `grpc.ClientConnInterface` (wrapped via `api.NewIntrospectionClient`)
    - `*ttrpc.Client` (wrapped via `api.NewTTRPCIntrospectionClient`)
  - Panics on unsupported type with `errdefs.ErrNotImplemented`.
- `introspectionRemote`
  - Concrete implementation holding `client api.TTRPCIntrospectionService`.
  - Methods:
    - `Plugins(ctx, filters...)` logs filters and forwards request.
    - `Server(ctx)` calls server info endpoint.
    - `PluginInfo(ctx, pluginType, id, options)` marshals `options` to protobuf `Any` via `typeurl.MarshalAnyToProto`.
- `convertIntrospection`
  - Thin adapter from `api.IntrospectionClient` to `api.TTRPCIntrospectionService`-shaped methods.

### Dependencies
- Containerd APIs/types:
  - `api/services/introspection/v1`
  - `core/introspection` service interface
- Error conversion:
  - `errgrpc.ToNative`, `errdefs.ErrNotImplemented`
- Transport:
  - `google.golang.org/grpc`
  - `github.com/containerd/ttrpc`
- Serialization:
  - `github.com/containerd/typeurl/v2`
  - protobuf `anypb`, `emptypb`
- Logging:
  - `github.com/containerd/log`

### Integration role
Sits at the boundary between callers expecting `introspection.Service` and underlying RPC clients. It provides transport-agnostic invocation behavior and consistent error semantics, enabling upstream components to use introspection without caring about gRPC vs TTRPC wiring.

### Risks / sharp edges
- Factory uses `panic` for unsupported client types; misuse is fail-fast and unrecoverable unless guarded by caller.
- `PluginInfo` option marshalling can fail at runtime depending on provided `options` object type.
- Minor typo in error message (`"runtime requst"`) may reduce diagnostics quality.
- Error normalization depends on `errgrpc.ToNative`; if a non-gRPC/TTRPC error slips through, mapping quality may vary.

### Study notes
- The design intentionally converges on `api.TTRPCIntrospectionService` as the internal method shape, using adapters for gRPC clients.
- `Plugins` includes debug logging of filters, useful for tracing introspection queries.
- Method signatures closely mirror API protobuf requests/responses, so behavior is mostly pass-through except for option marshalling and error translation.


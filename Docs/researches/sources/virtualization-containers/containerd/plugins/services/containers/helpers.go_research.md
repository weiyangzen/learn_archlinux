# Research: sources/virtualization-containers/containerd/plugins/services/containers/helpers.go

Source group: `group-028586-ba6facf3feba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/services/containers/helpers.go`

**Purpose**
- Marshals/unmarshals between internal model `core/containers.Container` and gRPC API model `api.Container`.

**Important symbols / data mapping**
- `containersToProto([]containers.Container) []*api.Container`: batch conversion helper.
- `containerToProto(*containers.Container) *api.Container`:
  - Converts `Runtime.Options`, `Spec`, and `Extensions` values via `typeurl.MarshalProto(...)` into `Any`.
  - Maps `SandboxID` -> API field `Sandbox`.
  - Converts `CreatedAt`/`UpdatedAt` with `protobuf.ToTimestamp`.
- `containerFromProto(*api.Container) containers.Container`:
  - Rebuilds `RuntimeInfo` only if `Runtime != nil`.
  - Copies `Extensions` map to `map[string]typeurl.Any`.
  - Maps API `Sandbox` -> model `SandboxID`.

**Dependencies**
- API types: `github.com/containerd/containerd/api/services/containers/v1`.
- Core model: `github.com/containerd/containerd/v2/core/containers`.
- Protobuf helpers: `pkg/protobuf`, `pkg/protobuf/types`, `typeurl/v2`.

**Integration role**
- Central schema boundary for service layer (`local.go`) so store logic stays model-centric while RPC stays proto-centric.

**Risks / edge cases**
- No nil-check on input to `containerFromProto`; callers passing nil proto container would panic.
- `containerFromProto` does not restore `CreatedAt`/`UpdatedAt` (likely store-owned), so timestamps are not caller-controlled.

**Study notes**
- Verify how `typeurl.Any` payloads are validated downstream (runtime options/spec extensions are opaque here).


## `sources/virtualization-containers/containerd/plugins/services/containers/local.go`

**Purpose**
- Implements the containers service business logic against metadata DB + container store, and emits lifecycle events.

**Important symbols / configuration**
- Plugin registration (`init`):
  - `Type: plugins.ServicePlugin`, `ID: services.ContainersService`.
  - Requires `EventPlugin` and `MetadataPlugin`.
  - Builds `local{Store, db, publisher}` from metadata DB and event publisher.
- `type local struct`:
  - Embeds `containers.Store` and holds `*metadata.DB`, `events.Publisher`.
  - Declares `var _ api.ContainersClient = &local{}` (used as in-process client-like backend).
- RPC-like methods:
  - `Get`, `List`, `ListStream`, `Create`, `Update`, `Delete`.
  - `Update` supports field-mask via `req.UpdateMask.Paths`.
- Tx helpers:
  - `withStore`, `withStoreView`, `withStoreUpdate` wrap bbolt view/update and inject tx into context via `boltutil.WithTransaction`.
- Event topics:
  - `"/containers/create"`, `"/containers/update"`, `"/containers/delete"`.

**Dependencies**
- Storage/metadata: `core/metadata`, `bbolt`, `boltutil`, `core/containers`.
- Events: `core/events`, API event payloads `api/events`.
- Error translation: `errgrpc.ToGRPC`.
- gRPC primitives for client-stream shim (`grpc`, metadata).

**Integration role**
- Acts as authoritative local implementation of container CRUD over metadata store.
- Bridges data conversion (`helpers.go`) and plugin/event ecosystem.
- Serves as backend for gRPC server adapter in `service.go`.

**Risks / edge cases**
- Potential nil dereference:
  - `Create` calls `containerFromProto(req.Container)` without nil guard.
  - `Update` accesses `req.Container.ID` before nil check on `req.Container`.
- Event publication happens after DB mutation; publish failure returns error but data change already committed (observable inconsistency between state and event stream).
- `localStream` gRPC methods mostly no-op (`Header`, `Trailer`, `SendMsg`, `RecvMsg`); acceptable for current in-process use, fragile if reused as general stream impl.

**Study notes**
- Inspect `metadata.NewContainerStore(...).Update/Delete/Create` semantics for conflict handling and validation.
- Check event consumers’ expectations around at-least-once/transactional guarantees.


## `sources/virtualization-containers/containerd/plugins/services/containers/service.go`

**Purpose**
- Exposes containers API as gRPC plugin by adapting the local service implementation.

**Important symbols / configuration**
- Plugin registration (`init`):
  - `Type: plugins.GRPCPlugin`, `ID: "containers"`.
  - Requires `plugins.ServicePlugin`.
  - Resolves `services.ContainersService` and wraps it in `service{local: api.ContainersClient}`.
- `type service`:
  - Implements `api.ContainersServer`.
  - Embeds `api.UnimplementedContainersServer` for forward compatibility.
- Methods:
  - `Register(*grpc.Server)` registers protobuf service.
  - `Get/List/Create/Update/Delete` directly proxy to `s.local`.
  - `ListStream` adapts client-stream (`local.ListStream`) to server-stream: reads until `io.EOF`, forwards messages via `stream.Send`.

**Dependencies**
- API container service proto package.
- Plugin framework (`plugin`, `registry`, `plugins/services`).
- gRPC server API.

**Integration role**
- Thin transport adapter layer between containerd plugin runtime and local CRUD/event implementation.

**Risks / edge cases**
- `ListStream` returns `nil` on context cancellation (`<-Done()`), which may hide cancellation cause from callers/logs.
- Stream loop relies on underlying `Recv()` behavior; for local implementation it is finite/in-memory, but behavior changes if backend implementation changes.

**Study notes**
- Compare with other containerd gRPC adapters to confirm cancellation/error reporting conventions for streaming RPCs.


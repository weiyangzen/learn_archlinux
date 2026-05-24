# Research: sources/virtualization-containers/containerd/plugins/services/snapshots/snapshotters.go

Source group: `group-028599-e065681b1f28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/services/snapshots/service.go`

**Purpose**
- Implements the gRPC-facing snapshots service (`SnapshotsServer`) and adapts RPC calls to underlying `snapshots.Snapshotter` implementations.
- Registers itself as a `plugins.GRPCPlugin` with ID `"snapshots"`.

**Important symbols / behavior**
- `type service struct { ss map[string]snapshots.Snapshotter }`: runtime registry of named snapshotters.
- `newService(...)`: resolves `services.SnapshotsService` and type-asserts to `map[string]snapshots.Snapshotter`.
- `getSnapshotter(name)`: validates snapshotter name and returns gRPC `InvalidArgument` errors when missing/unloaded.
- RPC methods map directly to snapshotter operations:
  - lifecycle: `Prepare`, `View`, `Mounts`, `Commit`, `Remove`
  - metadata: `Stat`, `Update`, `List`, `Usage`
  - maintenance: `Cleanup` (only if snapshotter implements `snapshots.Cleaner`)
- Conversion helpers:
  - mounts: `mount.ToProto`
  - snapshot info/usage: `proxy.InfoToProto`, `InfoFromProto`, `UsageToProto`
- Error normalization: most backend errors are wrapped with `errgrpc.ToGRPC(...)`.
- `List` streams in blocks of 100 entries via `Walk(...)` callback.

**Dependencies**
- API: `api/services/snapshots/v1`
- Core interfaces: `core/snapshots`, optional `snapshots.Cleaner`
- Conversion/util: `core/mount`, `core/snapshots/proxy`, protobuf `Empty`
- Plugin/runtime: `plugin`, `registry`, `plugins`, `services`
- Error/logging: `errdefs`, `errgrpc`, `log`, `grpc`

**Integration role**
- Acts as the transport boundary between containerd clients (gRPC) and snapshotter backends selected by name.
- Relies on the ServicePlugin-provided snapshotter map (from `snapshotters.go`).

**Risks / edge cases**
- `newService` uses a hard type assertion (`i.(map[string]snapshots.Snapshotter)`); mismatched plugin output would panic.
- `List` returns raw errors from `Walk`/stream send (not explicitly `errgrpc`-wrapped), so error shape may vary by source.
- `Cleanup` is optional; unsupported snapshotters return `NotImplemented`.
- No explicit limit/validation on labels/filter complexity at this layer (delegated to backend/metadata).

**Study notes**
- This file is a clean adapter layer: minimal business logic, mostly validation, option construction, conversion, and error translation.
- Useful to trace end-to-end snapshot operations from API to backend interface methods.

---

### `sources/virtualization-containers/containerd/plugins/services/snapshots/snapshotters.go`

**Purpose**
- Registers the snapshots **ServicePlugin** (`services.SnapshotsService`) that supplies the shared map of snapshotter instances.

**Important symbols / behavior**
- Plugin registration:
  - `Type: plugins.ServicePlugin`
  - `ID: services.SnapshotsService`
  - `Requires: plugins.MetadataPlugin`
- `InitFn`:
  - fetches metadata plugin via `ic.GetSingle(plugins.MetadataPlugin)`
  - returns `m.(*metadata.DB).Snapshotters()`

**Dependencies**
- `core/metadata` (`*metadata.DB`)
- plugin framework: `plugin`, `registry`, `plugins`, `services`

**Integration role**
- Provides the dependency consumed by `service.go`’s `newService`.
- Establishes metadata DB as the source of truth for available snapshotters.

**Risks / edge cases**
- Hard cast to `*metadata.DB` assumes metadata plugin concrete type; mismatch would panic.
- Availability and correctness of snapshotter map fully depend on metadata plugin initialization.

**Study notes**
- This is the wiring layer for dependency injection; it contains no RPC logic.
- Together with `service.go`, it forms a two-stage plugin chain: metadata DB -> snapshotter map -> gRPC snapshots service.


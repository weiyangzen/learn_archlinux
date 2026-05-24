# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/snapshots/proxy/convert.go

Source group: `group-033162-24083cb0655f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/snapshots/proxy/convert.go`

- **Purpose**: Pure conversion helpers between containerd internal snapshot types (`core/snapshots`) and gRPC/protobuf snapshot API types (`api/services/snapshots/v1`).
- **Important symbols/configuration**:
  - `KindToProto` / `KindFromProto`: enum mapping between `snapshots.Kind*` and `snapshotsapi.Kind_*`.
  - `InfoToProto` / `InfoFromProto`: map snapshot metadata fields (`Name`, `Parent`, `Kind`, timestamps, labels).
  - `UsageToProto` / `UsageFromProto`: map size/inode usage payloads.
  - Uses `pkg/protobuf.ToTimestamp` and `FromTimestamp` for time conversion.
- **Dependencies**:
  - `snapshotsapi` protobuf service/message package.
  - `core/snapshots` domain structs/enums.
  - `pkg/protobuf` timestamp adapters.
- **Integration role**: Shared translation layer used by proxy snapshotter RPC methods so transport format stays isolated from core snapshot interfaces.
- **Risks**:
  - Default branches map unknown kinds to `COMMITTED`/`KindCommitted`, which can silently coerce unexpected enum values.
  - No nil checks in `InfoFromProto`/`UsageFromProto`; callers must pass non-nil responses.
  - `Labels` map is passed through directly; mutability/aliasing depends on caller behavior.
- **Study notes**:
  - This file is intentionally stateless and deterministic; good candidate for focused unit tests on enum/time round-trips and unknown enum handling.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/snapshots/proxy/proxy.go`

- **Purpose**: Implements `snapshots.Snapshotter` as a gRPC client proxy (`proxySnapshotter`) that forwards operations to containerd snapshot service.
- **Important symbols/configuration**:
  - `NewSnapshotter(client, snapshotterName)` binds a gRPC client plus selected backend snapshotter name.
  - Methods covering full snapshot lifecycle: `Stat`, `Update`, `Usage`, `Mounts`, `Prepare`, `View`, `Commit`, `Remove`, `Walk`, `Cleanup`, `Close`.
  - `snapshotterName` is included in every request, acting as routing/config key for target snapshotter backend.
  - Option handling (`opts ...snapshots.Opt`) builds local `snapshots.Info` and forwards selected fields (mostly labels/parent).
- **Dependencies**:
  - gRPC API: `snapshotsapi.SnapshotsClient`.
  - Error adaptation: `errgrpc.ToNative` converts RPC errors to containerd-native error semantics.
  - Mount conversion: `core/mount.FromProto`.
  - Field mask type for partial updates: `pkg/protobuf/types.FieldMask`.
  - Local converters from `convert.go`.
- **Integration role**:
  - Transport adapter between higher-level snapshot consumers and remote snapshot service.
  - Keeps call signatures compatible with local `snapshots.Snapshotter` while delegating all stateful work to remote service.
  - `Walk` bridges streaming `List` RPC to callback-based iteration (`snapshots.WalkFunc`).
- **Risks**:
  - `Close()` is a no-op; lifecycle of underlying gRPC connection is external and can be mishandled if callers assume close semantics here.
  - `Walk` stops immediately on callback error, so partial iteration is expected behavior and must be handled upstream.
  - `Prepare`/`View`/`Commit` only forward fields extracted from opts (labels/parent), so any option not represented in `snapshots.Info` won’t cross transport.
  - `Update` always sends a field mask object (possibly empty paths), which may have backend-specific interpretation.
- **Study notes**:
  - Error-path consistency is strong: almost every RPC error is normalized via `errgrpc.ToNative`.
  - `Walk` stream loop handles both `io.EOF` and `nil` response termination; useful to compare with other containerd streaming proxy implementations for pattern consistency.


# Research: sources/virtualization-containers/containerd/core/snapshots/proxy/convert.go

Source group: `group-028415-f1683c58a102`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/snapshots/proxy/convert.go`

- **Purpose:** Pure conversion helpers between in-process snapshot domain types (`core/snapshots`) and gRPC API protobuf types (`api/services/snapshots/v1`).
- **Important symbols:**
  - `KindToProto` / `KindFromProto`: enum bridge for snapshot kind.
  - `InfoToProto` / `InfoFromProto`: map snapshot metadata (`Name`, `Parent`, `Kind`, `Labels`, timestamps).
  - `UsageToProto` / `UsageFromProto`: map inode/size usage structs.
- **Configuration/behavior details:**
  - Unknown `Kind` values fall back to `COMMITTED` / `KindCommitted` in both directions (lossy defaulting).
  - Timestamp conversion depends on `pkg/protobuf` helpers (`ToTimestamp`, `FromTimestamp`), so zero/invalid time handling is centralized there.
- **Dependencies:** `snapshotsapi` protobuf package, `core/snapshots` domain package, and containerd protobuf time helpers.
- **Integration role:** Shared translator layer used by proxy snapshotter methods so transport details stay isolated from business interface code.
- **Risks and study notes:**
  - `InfoFromProto` assumes non-nil input; nil from caller would panic.
  - Defaulting unknown enum values to committed can hide protocol/version mismatches.
  - Good follow-up: inspect callers to confirm nil safety and whether explicit unknown-kind handling is ever needed.

## FILE: `sources/virtualization-containers/containerd/core/snapshots/proxy/proxy.go`

- **Purpose:** gRPC-backed implementation of `snapshots.Snapshotter`; adapts local snapshotter interface calls into `SnapshotsClient` RPCs.
- **Important symbols:**
  - `NewSnapshotter(client, snapshotterName)` creates `proxySnapshotter`.
  - `proxySnapshotter` fields: `client` (RPC client), `snapshotterName` (target backend selector passed on every request).
  - Interface methods implemented: `Stat`, `Update`, `Usage`, `Mounts`, `Prepare`, `View`, `Commit`, `Remove`, `Walk`, `Cleanup`, `Close`.
- **Configuration/behavior details:**
  - `Update` always sends a `FieldMask` from variadic `fieldpaths`.
  - `Prepare`/`View` apply `snapshots.Opt` to a local `snapshots.Info`, but only forward `Labels`.
  - `Commit` forwards `Name`, `Key`, plus `Parent`/`Labels` from options-derived local info.
  - `Walk` streams `List` responses and invokes callback per `Info`.
- **Dependencies:** `snapshotsapi` RPC client, `errgrpc.ToNative` error translation, `mount.FromProto`, conversion helpers from `convert.go`, and protobuf `FieldMask` type.
- **Integration role:** Transport adapter enabling components that expect `snapshots.Snapshotter` to operate over remote/containerd RPC instead of direct in-process snapshotter implementation.
- **Risks and study notes:**
  - `Walk` treats `resp == nil` as normal termination; if nil responses are unexpected, this may silently truncate iteration.
  - Callback errors in `Walk` are returned directly (not gRPC-translated), which is correct but semantically different from RPC failures.
  - `Close` is a no-op; lifecycle management of underlying gRPC connection is external and must be handled by caller.
  - Option handling is selective (`Labels`/`Parent` only); verify no important `snapshots.Opt` fields are unintentionally dropped for prepare/view/commit flows.



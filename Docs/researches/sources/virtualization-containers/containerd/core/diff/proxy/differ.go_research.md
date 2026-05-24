# Research: sources/virtualization-containers/containerd/core/diff/proxy/differ.go

Source group: `group-028371-f6f061948f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/diff/proxy/differ.go`

**Purpose**
- Implements a gRPC-backed diff/applier adapter (`diffRemote`) for containerd’s `core/diff` interfaces.
- Bridges local diff operations (`Apply`, `Compare`) to remote `diffapi.DiffClient` RPCs.

**Important symbols and configuration**
- `NewDiffApplier(client diffapi.DiffClient) any`
  - Factory returning `*diffRemote` as `any` (likely used where caller performs interface assertions/registration).
- `type diffRemote struct { client diffapi.DiffClient }`
  - Holds the RPC client dependency.
- `Apply(...)`
  - Builds `diff.ApplyConfig` from `diff.ApplyOpt` list.
  - Converts `ProcessorPayloads` to protobuf `Any` via `typeurl.MarshalProto`.
  - Emits progress callbacks: `0` before RPC, `desc.Size` after success.
  - Sends `diffapi.ApplyRequest` with descriptor/mount conversions and `SyncFs`.
- `Compare(...)`
  - Builds `diff.Config` from `diff.Opt`.
  - Propagates epoch from context (`epoch.FromContext`) into `SourceDateEpoch` when unset.
  - Sends `diffapi.DiffRequest` with mounts/media type/reference/labels/source-date-epoch.

**Dependencies**
- API/proto layer: `diffapi` (`api/services/diff/v1`), protobuf timestamp (`timestamppb`), `ptypes.Any`.
- Conversion helpers: `oci.DescriptorToProto` / `DescriptorFromProto`, `mount.ToProto`.
- Error mapping: `errgrpc.ToNative` converts gRPC errors into containerd-native error defs.
- Reproducibility/time control: `pkg/epoch`.
- Payload encoding: `typeurl/v2`.

**Integration role**
- Acts as the proxy transport implementation for diff operations in distributed/plugin setups.
- Keeps caller-facing signatures in OCI/containerd types while handling wire-format translation and RPC invocation internally.
- Central point for carrying optional diff/apply metadata (labels, media type, processor payloads, sync behavior, source date epoch).

**Risks / edge considerations**
- `NewDiffApplier` returns `any`: compile-time interface guarantees are deferred to call sites.
- Progress reporting is coarse (start/end only), not streaming; callers may assume finer granularity incorrectly.
- `config.Progress(desc.Size)` uses input descriptor size, not returned applied descriptor size.
- `typeurl.MarshalProto(v)` return is used directly; if payload value quality is bad, failure behavior depends on downstream handling.
- Epoch precedence rule is subtle: context epoch only applies when `config.SourceDateEpoch == nil`.

**Study notes**
- Compare with local/non-proxy diff implementation to understand expected interface(s) and behavior parity.
- Trace where `ProcessorPayloads` are consumed server-side to understand payload schema contracts.
- Inspect callers relying on epoch propagation for reproducible layers; this file enforces the fallback behavior.


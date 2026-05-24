# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/proxy/differ.go

Source group: `group-033139-107fac93525a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/proxy/differ.go`

**Purpose**
- Implements a gRPC-backed `diff` adapter (`diffRemote`) that provides remote `Apply` and `Compare` operations for container layer diffs.
- Bridges local containerd core interfaces (`diff`, `mount`, OCI descriptors) with protobuf service messages (`diffapi`).

**Important symbols / configuration**
- `NewDiffApplier(client diffapi.DiffClient) interface{}`
  - Factory returning `*diffRemote` as an opaque interface (likely used where both comparer/applier behaviors are expected).
- `type diffRemote struct { client diffapi.DiffClient }`
  - Holds RPC client dependency.
- `Apply(...)`
  - Builds `diff.ApplyConfig` from `diff.ApplyOpt`.
  - Converts `config.ProcessorPayloads` via `typeurl.MarshalProto` into `map[string]*ptypes.Any`.
  - Optional progress callback behavior: `Progress(0)` before RPC, `Progress(desc.Size)` after success.
  - Sends `diffapi.ApplyRequest` with fields: `Diff`, `Mounts`, `Payloads`, `SyncFs`.
- `Compare(...)`
  - Builds `diff.Config` via `diff.Opt`.
  - Fills `SourceDateEpoch` from context (`epoch.FromContext`) if unset in config.
  - Converts epoch to protobuf timestamp (`timestamppb.New`).
  - Sends `diffapi.DiffRequest` with fields: `Left`, `Right`, `MediaType`, `Ref`, `Labels`, `SourceDateEpoch`.

**Dependencies**
- API/proto: `github.com/containerd/containerd/api/services/diff/v1` (`DiffClient`, requests/responses).
- Error mapping: `errgrpc.ToNative` to normalize gRPC errors into containerd-native errors.
- Serialization/type plumbing: `typeurl/v2`, containerd `ptypes.Any`.
- OCI conversion helpers: `pkg/oci` (`DescriptorToProto`, `DescriptorFromProto`).
- Mount conversion helpers: `core/mount` (`ToProto`).
- Reproducibility/time control: `pkg/epoch`, protobuf `timestamppb`.

**Integration role**
- Sits at the proxy boundary in vendored containerd code: consumers call standard diff APIs, this implementation forwards to remote diff service over gRPC.
- Preserves option-driven behavior (labels, media type, reference, sync fs, processor payloads, source date epoch) while translating formats.

**Risks / caveats**
- `Apply` progress is coarse (start/end only), not streaming actual byte progress.
- `typeurl.MarshalProto(v)` return is used directly; if marshal semantics ever change, payload validation could become a hidden failure mode.
- `SourceDateEpoch` precedence is subtle: explicit config value overrides context epoch.
- Returned type from `NewDiffApplier` is `interface{}` (less compile-time clarity at call site).

**Study notes**
- This file is thin glue, so behavior is largely dictated by:
  - `diff.ApplyOpt` / `diff.Opt` implementations (how config is populated),
  - diff service server-side handling of `ApplyRequest`/`DiffRequest`,
  - conversion helpers in `pkg/oci` and `core/mount`.
- For deeper understanding, trace corresponding service implementation and option constructors.


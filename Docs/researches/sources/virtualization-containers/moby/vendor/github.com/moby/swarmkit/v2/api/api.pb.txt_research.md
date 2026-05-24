# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/api.pb.txt

Source group: `group-033773-2ed02fa6e079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/README.md`

**Purpose**
- Defines the API generation and compatibility policy for SwarmKit protobuf artifacts in this vendored tree.

**Important symbols / configuration**
- `.pb.go` files are generated artifacts and must not be edited directly.
- Regeneration entrypoint is `make generate`.
- `api.pb.txt` is the merged descriptor snapshot used as the API freeze baseline.
- Release process freezes API at minor-version granularity (e.g., `1.0.txt`, patch omitted).

**Dependencies**
- Protobuf toolchain and SwarmKit proto sources.
- Compatibility workflow inspired by Go’s API freeze/check process.

**Integration role**
- Acts as governance for all RPC/message contracts consumed by manager/worker/control-plane components.
- Provides the rule set maintainers must follow before vendoring/releasing API changes.

**Risks**
- Manual edits to generated files can silently diverge from source `.proto`.
- Failing to rotate/freeze `api.pb.txt` per release can weaken backward-compat guarantees.
- Descriptor filtering (if introduced) can hide meaningful API changes if not carefully designed.

**Study notes**
- Treat this README as the “contract process” document; actual schema surface is in `api.pb.txt` and the underlying `.proto` files.
- For behavioral changes, inspect `.proto` diffs first, then regenerated descriptor diffs.


### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/api.pb.txt`

**Purpose**
- Machine-readable merged `FileDescriptorProto` set for SwarmKit + key dependencies.
- Serves as the canonical API compatibility snapshot across messages, enums, services, method streaming flags, and custom options/extensions.

**Important symbols / configuration**
- Includes core upstream descriptors: `google/protobuf/*` (timestamp, duration, wrappers, descriptor, any).
- Includes `gogoproto/gogo.proto` extension set (notably option IDs like `65001`, `65003`, `65004`, `66001`, etc.) that shape Go codegen behavior and naming/nullability/custom types.
- Includes SwarmKit API proto domains:
  - Data model: `types.proto`, `specs.proto`, `objects.proto`
  - Control-plane RPCs: `control.proto`, `dispatcher.proto`, `ca.proto`, `raft.proto`, `resource.proto`, `watch.proto`, `logbroker.proto`, `health.proto`, `snapshot.proto`
- Includes SwarmKit protobuf plugin extensions (`plugin.proto`), especially:
  - `store_object` metadata
  - `tls_authorization` method option (`73626345`) used on many RPC methods
- Includes vendored etcd raft wire schema (`go.etcd.io/etcd/raft/v3/raftpb/raft.proto`).

**Dependencies**
- Strongly coupled to protobuf descriptor schema and gogo/protobuf extension semantics.
- Inter-file dependency graph is explicit in each `file { dependency: ... }` block.
- SwarmKit control/raft/watch/logging APIs depend on shared object/spec/type messages.

**Integration role**
- Defines the contract boundary between:
  - swarm managers and workers (dispatcher, logbroker, resource allocator)
  - control clients and manager APIs (control, CA, watch, health)
  - raft membership/message transport internals (raft + etcd raftpb)
- Enables compatibility checks by comparing descriptor snapshots across releases.

**Risks**
- High blast radius: field numbers, oneof layout, enum values, or method signatures changed here (via proto edits) can break wire compatibility.
- Custom option IDs are non-obvious; misusing/removing gogo/plugin options can alter generated Go APIs without obvious proto shape changes.
- Security/authorization depends on method options (`tls_authorization`) being correctly present and interpreted by runtime interceptors.
- Mixed legacy/deprecated fields remain in schema; accidental reuse/removal can cause regressions for old clients.
- Descriptor noise can obscure meaningful deltas during review.

**Study notes**
- Best reading strategy: treat this as an index, then inspect source `.proto` files per domain.
- High-value areas to review first:
  1. `types.proto` + `specs.proto` for core workload model.
  2. `objects.proto` for persisted object envelope/versioning.
  3. `control.proto` for external manager API surface.
  4. `dispatcher.proto`/`watch.proto`/`logbroker.proto` for streaming semantics.
  5. `raft.proto` + `raftpb/raft.proto` for consensus transport/state transitions.
- Track these compatibility-sensitive elements during diffs: field numbers, enum numeric values, `oneof` membership, service method IO types, streaming flags, and custom method/message options.


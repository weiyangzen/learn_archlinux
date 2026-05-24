# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/types/worker_vtproto.pb.go

Source group: `group-033532-56ef72ce4a03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/types/worker.pb.go`

**Purpose**
- Go protobuf runtime bindings for `worker.proto` messages in `moby.buildkit.v1.types`.
- Defines data model used to represent BuildKit worker metadata and policies at API boundaries.

**Important symbols/config**
- Messages: `WorkerRecord`, `GCPolicy`, `BuildkitVersion`, `CDIDevice`.
- `WorkerRecord` fields: `ID`, `Labels`, `platforms` (`[]*pb.Platform`), `GCPolicy`, `BuildkitVersion`, `CDIDevices`.
- `GCPolicy` includes compatibility note: `reservedSpace` renamed from `freeBytes`.
- Descriptor/type plumbing: `File_github_com_moby_buildkit_api_types_worker_proto`, `TypeBuilder`, raw descriptor gzip.

**Dependencies**
- `github.com/moby/buildkit/solver/pb` for `pb.Platform`.
- `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`).
- `reflect`, `sync`, `unsafe` for generated descriptor/runtime internals.

**Integration role**
- Canonical generated API model used by BuildKit components and vendored Moby code for protobuf serialization/deserialization and reflection.
- Acts as the stable schema contract for worker capability/version/device metadata exchange.

**Risks**
- Generated file: manual edits will be lost and can desync from `.proto`.
- Uses `unsafe` in descriptor compression path; expected for generated code but increases sensitivity to toolchain/runtime mismatches.
- Field naming mixes styles (`ID`, `GCPolicy`, `platforms`) due to proto definitions; easy to misuse in handwritten interop code.

**Study notes**
- Treat `.proto` as source of truth; regenerate this file from schema/tooling changes.
- Pay attention to field numbers (wire compatibility) and map/repeated semantics when evolving schema.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/types/worker.proto`

**Purpose**
- Authoritative protobuf schema for BuildKit worker records and related policy/version/device messages.

**Important symbols/config**
- Package: `moby.buildkit.v1.types`.
- `option go_package = "github.com/moby/buildkit/api/types;moby_buildkit_v1_types"`.
- Import: `github.com/moby/buildkit/solver/pb/ops.proto` for `pb.Platform`.
- Messages:
  - `WorkerRecord`
  - `GCPolicy` (`all`, `keepDuration`, `filters`, `reservedSpace`, `maxUsedSpace`, `minFreeSpace`)
  - `BuildkitVersion`
  - `CDIDevice` (`Name`, `AutoAllow`, `Annotations`, `OnDemand`)

**Dependencies**
- External proto dependency on BuildKit solver `ops.proto`.
- Downstream codegen consumers: standard Go protobuf + vtprotobuf fast-path generator.

**Integration role**
- Defines wire-level contract between producers/consumers of worker metadata.
- Drives both standard runtime code (`worker.pb.go`) and optimized vtprotobuf code (`worker_vtproto.pb.go`).

**Risks**
- Changing field numbers/types breaks wire compatibility.
- Mixed casing in field names (`Name` vs `platforms`) propagates to generated APIs and may cause style/interop friction.
- Rename comment (`reservedSpace` from `freeBytes`) signals legacy compatibility concerns; further renames need care.

**Study notes**
- Schema-first evolution: only additive/compatible changes unless coordinated migrations exist.
- Keep import graph stable; this proto is foundational for worker capability reporting.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/types/worker_vtproto.pb.go`

**Purpose**
- vtprotobuf-generated performance-oriented helpers for the same `worker.proto` messages.
- Provides faster clone/equality/size/marshal/unmarshal paths than generic protobuf reflection paths.

**Important symbols/config**
- Methods per message: `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`.
- Message-typed equality helpers: `EqualMessageVT`.
- Unknown field preservation via `unknownFields` copy/append.
- Error paths use `protohelpers` (`ErrIntOverflow`, `ErrInvalidLength`, `Skip`).

**Dependencies**
- `github.com/planetscale/vtprotobuf/protohelpers`.
- `google.golang.org/protobuf/proto` + `protoimpl`.
- `github.com/moby/buildkit/solver/pb` for nested `pb.Platform` VT methods.

**Integration role**
- Drop-in optimized serialization layer for hot paths in BuildKit/Moby protobuf handling.
- Keeps wire compatibility with schema while reducing alloc/cpu costs via sized-buffer encoding and specialized decode loops.

**Risks**
- Generated fast-path code is complex and low-level; manual modification is unsafe.
- Map encoding iteration order is non-deterministic (Go map semantics), so binary output ordering can vary while remaining wire-valid.
- Tight coupling to generated VT methods on dependencies (`pb.Platform`); regeneration/version skew can break builds.

**Study notes**
- Regenerate alongside `worker.pb.go` whenever schema or generator versions change.
- For debugging protocol issues, compare VT and standard paths to isolate generator/runtime mismatch problems.


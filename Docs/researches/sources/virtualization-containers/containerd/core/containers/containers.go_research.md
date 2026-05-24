# Research: sources/virtualization-containers/containerd/core/containers/containers.go

Source group: `group-028365-4fd26b738ec0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/containers/containers.go`

**Purpose**
Defines containerd’s core container metadata model and the storage contract (`Store`) for CRUD/list operations on container records. This file is a domain interface/type definition layer, not an implementation.

**Important symbols / configuration**
- `type Container struct`  
  Canonical persisted container record with lifecycle and runtime linkage fields:
  - Identity/ownership: `ID` (required, immutable), `SandboxID` (optional, immutable after create).
  - Metadata: `Labels` (mutable), `Extensions` (client metadata via `map[string]typeurl.Any`).
  - Image/runtime/spec: `Image` (mutable), `Runtime RuntimeInfo` (required, immutable), `Spec typeurl.Any` (required, mutable).
  - Rootfs linkage: `SnapshotKey` (mutable), `Snapshotter` (immutable).
  - Timestamps: `CreatedAt`, `UpdatedAt`.
- `type RuntimeInfo struct`
  - `Name`: runtime selector.
  - `Options typeurl.Any`: runtime-specific opaque options.
- `type Store interface`
  - `Get`, `List`, `Create`, `Update`, `Delete`.
  - `Update(...fieldpaths)` supports partial mutation semantics.

**Dependencies**
- `context.Context` for request scoping/cancellation across store operations.
- `time.Time` for creation/update timestamps.
- `github.com/containerd/typeurl/v2` for polymorphic payloads (`Spec`, `Runtime.Options`, `Extensions`).

**Integration role**
This is a boundary contract used by higher-level container lifecycle code and lower-level metadata backends. Implementations must enforce mutability/immutability rules documented on fields, and consumers rely on this contract to translate container metadata into task creation inputs (runtime config + snapshot mounts lookup via `SnapshotKey`/`Snapshotter`).

**Risks / sharp edges**
- `typeurl.Any` fields are flexible but weakly typed at compile time; mismatched type registration/decoding can fail at runtime.
- Mutability constraints are comment-defined; if store implementations do not strictly enforce them, invariants can drift.
- `Update` with `fieldpaths` requires consistent field-path semantics across backends; divergence can cause partial-update bugs.
- `Extensions` and `Labels` are user-provided maps; potential for unbounded metadata growth or key conflicts without policy.
- No explicit versioning/ETag in interface; concurrent updates may need external conflict control in implementation.

**Study notes**
- Treat this file as the canonical schema/contract for container records in this codebase slice.
- Follow-up reading should target concrete `Store` implementations to see:
  - how field-path updates are validated/applied,
  - where immutable fields are guarded,
  - how `typeurl.Any` values are marshaled and type-checked,
  - what error types are returned (especially not-found/update conflicts).


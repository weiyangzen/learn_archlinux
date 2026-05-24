# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/containers/containers.go

Source group: `group-033135-ed767cba6718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/containers/containers.go`

### Purpose
Defines the core **container metadata model** and the **storage interface** for containerd’s container records. This is data-plane state for container definitions (not running task state), used as input when creating tasks.

### Important symbols and configuration
- `type Container struct`
  - Identity/lifecycle fields: `ID` (required, immutable), `CreatedAt`, `UpdatedAt`.
  - Mutable metadata: `Labels`, `Image`, `Spec`, `SnapshotKey`, `Extensions`.
  - Runtime binding: `Runtime RuntimeInfo` (required, immutable runtime choice).
  - Rootfs linkage: `SnapshotKey`, `Snapshotter` (snapshotter immutable after create).
  - Isolation grouping: `SandboxID` (optional, immutable after create).
- `type RuntimeInfo struct`
  - `Name`: runtime identifier.
  - `Options`: runtime-specific opaque payload (`typeurl.Any`).
- `type Store interface`
  - CRUD + list: `Get`, `List(filters...)`, `Create`, `Update(fieldpaths...)`, `Delete`.
  - `Update` supports partial mutation via field paths.

### Dependencies
- Standard:
  - `context` for request scoping/cancellation.
  - `time` for timestamps.
- External:
  - `github.com/containerd/typeurl/v2` for polymorphic typed payloads (`Spec`, runtime `Options`, `Extensions`).

### Integration role
- Acts as a **contract layer** between higher-level container lifecycle logic and concrete metadata backends.
- `Container` objects provide the pinned resources/config used later to construct task create requests (especially runtime spec + snapshot lookup inputs).
- `Store` abstraction allows pluggable persistence implementations while keeping caller semantics stable.

### Risks and edge cases
- Heavy use of `typeurl.Any` introduces runtime type-resolution/validation risk if producers and consumers disagree on payload types.
- Mutability rules are documented in comments, but correctness depends on `Store` implementations strictly enforcing immutability constraints.
- `Update(...fieldpaths)` can cause partial-update bugs if field path handling is inconsistent across backends.
- `List(...filters)` is string-filter driven; malformed/unsupported filters may create behavior differences between implementations.

### Study notes
- Treat this file as a **domain interface definition**, not business logic.
- To understand actual guarantees (immutability enforcement, filter grammar, error behavior), inspect concrete `Store` implementations and API-layer validation paths.
- Follow where `Spec` and `RuntimeInfo.Options` are serialized/deserialized to map real runtime schema expectations.


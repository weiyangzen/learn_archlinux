# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/api/events/namespace_fieldpath.pb.go

Source group: `group-033110-08ce47e9288a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `container.pb.go`
- Purpose: Generated Go bindings for `container.proto`; defines wire/runtime types for container lifecycle events.
- Important symbols/config: `ContainerCreate`, `ContainerUpdate`, `ContainerDelete`, nested `ContainerCreate_Runtime`; `File_github_com_containerd_containerd_api_events_container_proto`; `protoimpl.EnforceVersion(...)` guards.
- Dependencies: Protobuf runtime (`protoreflect`, `protoimpl`), `google.protobuf.Any` (`anypb`), blank import of containerd `api/types` for extension registration side effects.
- Integration role: Canonical serialization/deserialization layer used by containerd event publisher/subscribers in vendored Moby code.
- Risks/study notes: Generated file (do not edit); runtime options are packed in `Any` and require matching type registration to decode safely; map field `labels` is represented via generated entry messages.

### `container.proto`
- Purpose: Source schema for container events (create/update/delete).
- Important symbols/config: `ContainerCreate` (with nested `Runtime{name, options}`), `ContainerUpdate{id,image,labels,snapshot_key}`, `ContainerDelete{id}`; `option (containerd.types.fieldpath_all)=true`.
- Dependencies: `google/protobuf/any.proto`; containerd `types/fieldpath.proto`.
- Integration role: Single source of truth for generated Go event types and fieldpath accessors.
- Risks/study notes: `Runtime.options` is intentionally opaque (`Any`); compatibility relies on stable field numbers and additive schema changes.

### `container_fieldpath.pb.go`
- Purpose: Generated fieldpath lookup helpers (`Field([]string) (string,bool)`) for container event messages.
- Important symbols/config: `Field` methods on `ContainerCreate`, `ContainerCreate_Runtime`, `ContainerUpdate`, `ContainerDelete`.
- Dependencies: `github.com/containerd/typeurl/v2` for `Any` decode, `strings` for map key joining.
- Integration role: Supports generic filter/introspection logic over event payloads without manual type switches.
- Risks/study notes: Commented caveat for nested message traversal assumptions; map lookup flattens remaining path with `"."`; failed `Any` decode or missing `Field` adaptor returns false.

### `content.pb.go`
- Purpose: Generated Go bindings for content store events.
- Important symbols/config: `ContentCreate{digest,size}`, `ContentDelete{digest}`, file descriptor globals and proto runtime scaffolding.
- Dependencies: Protobuf runtime; blank `api/types` import for fieldpath extension linkage.
- Integration role: Event payload definitions for content add/remove notifications.
- Risks/study notes: Generated-only maintenance; numeric fields serialize fine but downstream string-only fieldpath access has gaps (see companion fieldpath file).

### `content.proto`
- Purpose: Schema for content events in `containerd.events`.
- Important symbols/config: `ContentCreate` and `ContentDelete`; `fieldpath_all=true`.
- Dependencies: containerd `types/fieldpath.proto`.
- Integration role: Feeds both protobuf message generation and fieldpath method generation.
- Risks/study notes: `digest` is the stable key; `size` exists in schema but not all generic fieldpath tooling handles non-string types.

### `content_fieldpath.pb.go`
- Purpose: Generated fieldpath accessors for content events.
- Important symbols/config: `Field` on `ContentCreate` and `ContentDelete`; explicit `// unhandled: size`.
- Dependencies: None beyond package scope.
- Integration role: Enables filtering by `digest`; partial support for `ContentCreate`.
- Risks/study notes: `size` cannot be queried through this accessor, so fieldpath-based filters on size will fail silently (`false`).

### `doc.go`
- Purpose: Package documentation stub for `events`.
- Important symbols/config: Declares package intent: protobuf types for containerd events.
- Dependencies: None.
- Integration role: GoDoc/package-level context for vendored API.
- Risks/study notes: Informational only; no runtime behavior.

### `image.pb.go`
- Purpose: Generated Go bindings for image events.
- Important symbols/config: `ImageCreate`, `ImageUpdate`, `ImageDelete` with `name` and `labels` map fields.
- Dependencies: Protobuf runtime; blank `api/types` import.
- Integration role: Event contract for image metadata lifecycle notifications.
- Risks/study notes: Proto package is `containerd.services.images.v1` while Go package is `events`; consumers must rely on concrete Go types, not assume proto package name parity.

### `image.proto`
- Purpose: Source schema for image lifecycle events.
- Important symbols/config: Package `containerd.services.images.v1`; `fieldpath_all=true`; messages for create/update/delete.
- Dependencies: containerd `types/fieldpath.proto`.
- Integration role: Defines event payload shape, especially mutable `labels`.
- Risks/study notes: Package differs from most other event protos (`containerd.events`), which can surprise cross-language/event-router assumptions.

### `image_fieldpath.pb.go`
- Purpose: Generated fieldpath helpers for image events.
- Important symbols/config: `Field` for `name`, `labels` maps, and delete `name`.
- Dependencies: `strings` for joining nested label keys.
- Integration role: Supports fieldpath-driven filtering on image name/labels.
- Risks/study notes: Labels are special-cased string map lookups; dotted key joining can collide with literal dots in label keys depending on caller conventions.

### `namespace.pb.go`
- Purpose: Generated Go bindings for namespace events.
- Important symbols/config: `NamespaceCreate`, `NamespaceUpdate`, `NamespaceDelete`; `labels` maps for create/update.
- Dependencies: Protobuf runtime; blank `api/types` import.
- Integration role: Event payloads for namespace lifecycle and metadata change tracking.
- Risks/study notes: Generated map-entry plumbing is standard but requires deterministic handling by consumers if they compare serialized forms.

### `namespace.proto`
- Purpose: Schema for namespace lifecycle events.
- Important symbols/config: create/update/delete messages; `fieldpath_all=true`.
- Dependencies: containerd `types/fieldpath.proto`.
- Integration role: Drives generated protobuf and fieldpath code for namespace events.
- Risks/study notes: Only name/labels modeled; any future namespace attributes must be additive to preserve wire compatibility.

### `namespace_fieldpath.pb.go`
- Purpose: Generated fieldpath accessors for namespace events.
- Important symbols/config: `Field` methods for `name` and map-based `labels`.
- Dependencies: `strings`.
- Integration role: Enables simple policy/filter logic over namespace events.
- Risks/study notes: Same label key path-join caveat as image/container update files.

### `sandbox.pb.go`
- Purpose: Generated Go bindings for sandbox lifecycle events.
- Important symbols/config: `SandboxCreate`, `SandboxStart`, `SandboxExit{sandbox_id,exit_status,exited_at}`.
- Dependencies: Protobuf runtime, `google.protobuf.Timestamp`.
- Integration role: Carries sandbox runtime state transitions, notably exit status/time.
- Risks/study notes: Unlike other event protos here, no fieldpath extension import side effect appears; check expectations if generic fieldpath tooling assumes it.

### `sandbox.proto`
- Purpose: Source schema for sandbox events.
- Important symbols/config: `SandboxCreate`, `SandboxStart`, `SandboxExit`; `go_package` only.
- Dependencies: `google/protobuf/timestamp.proto`.
- Integration role: Defines sandbox event contract used by generated Go types.
- Risks/study notes: No `fieldpath_all` option set, yet a fieldpath-generated file exists in this tree; generator behavior/config likely broader than per-file option.

### `sandbox_fieldpath.pb.go`
- Purpose: Generated fieldpath helpers for sandbox messages.
- Important symbols/config: Access only `sandbox_id`; marks `exit_status` and `exited_at` unhandled.
- Dependencies: None.
- Integration role: Limited fieldpath filtering for sandbox events.
- Risks/study notes: Numeric/time fields not queryable through fieldpath API, reducing usefulness for exit-condition filters.

### `snapshot.pb.go`
- Purpose: Generated Go bindings for snapshotter events.
- Important symbols/config: `SnapshotPrepare{key,parent,snapshotter}`, `SnapshotCommit{key,name,snapshotter}`, `SnapshotRemove{key,snapshotter}`.
- Dependencies: Protobuf runtime; blank `api/types` import.
- Integration role: Models snapshot lifecycle operations for storage-layer observability.
- Risks/study notes: Field numbers skip to `snapshotter = 5`, implying historical/reserved fields; avoid renumbering assumptions.

### `snapshot.proto`
- Purpose: Schema for snapshot events.
- Important symbols/config: Same three messages; `fieldpath_all=true`; `snapshotter` on field number 5.
- Dependencies: containerd `types/fieldpath.proto`.
- Integration role: Source for protobuf and fieldpath generation.
- Risks/study notes: Non-contiguous field numbering is intentional for compatibility; preserve on evolution.

### `snapshot_fieldpath.pb.go`
- Purpose: Generated fieldpath accessors for snapshot messages.
- Important symbols/config: Full string-field coverage (`key`, `parent`/`name`, `snapshotter`).
- Dependencies: None.
- Integration role: Cleanest fieldpath support among this set; good for generic filters.
- Risks/study notes: Only string fields exist, so no unhandled scalar limitations here.

### `task.pb.go`
- Purpose: Generated Go bindings for rich task/process lifecycle events.
- Important symbols/config: `TaskCreate`, `TaskStart`, `TaskDelete`, `TaskIO`, `TaskExit`, `TaskOOM`, `TaskExecAdded`, `TaskExecStarted`, `TaskPaused`, `TaskResumed`, `TaskCheckpointed`.
- Dependencies: Protobuf runtime; `containerd/api/types.Mount`; `google.protobuf.Timestamp`; blank fieldpath extension import via proto.
- Integration role: Core runtime event surface for container process lifecycle, execs, I/O wiring, exits, and checkpoints.
- Risks/study notes: High schema breadth increases compatibility pressure; IDs have nuanced semantics (`TaskDelete.id` default empty means init exec); repeated mounts and timestamps require careful consumer decoding.

### `task.proto`
- Purpose: Source schema for task/process lifecycle events.
- Important symbols/config: 11 message types; imports mount + timestamp; `fieldpath_all=true`; explicit comment on `TaskDelete.id` semantics.
- Dependencies: `timestamp.proto`, `mount.proto`, `fieldpath.proto`.
- Integration role: Primary contract for task events emitted/consumed across containerd components.
- Risks/study notes: Several numeric/timestamp fields exist that fieldpath helpers only partially support; policy engines relying solely on fieldpath may miss key predicates.

### `task_fieldpath.pb.go`
- Purpose: Generated fieldpath methods for task event messages.
- Important symbols/config: `Field` methods across all task messages; `TaskIO.terminal` stringified via `fmt.Sprint`; multiple `// unhandled` annotations (`pid`, `exit_status`, `exited_at`, `rootfs`).
- Dependencies: `fmt`.
- Integration role: Provides generic extraction for string fields and some booleans, enabling broad but incomplete query support.
- Risks/study notes: Incomplete handling is the major limitation; nested traversal assumes child implements `Field`; numeric/time/rootfs-based filtering requires custom logic outside this API.


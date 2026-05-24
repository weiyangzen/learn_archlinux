# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/container_fieldpath.pb.go

Source group: `group-028722-14af61bfc54d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/container.pb.go`
- **Purpose:** Generated Go bindings for `events/container.proto` (event payload structs + protobuf reflection/descriptor plumbing).
- **Important symbols/config:** `ContainerCreate`, `ContainerCreate_Runtime` (`name`, `options:anypb.Any`), `ContainerUpdate` (`labels` map, `snapshot_key`), `ContainerDelete`; descriptor globals (`File_events_container_proto`, rawDesc gzip/type builder).
- **Dependencies/integration:** `protoimpl`, `protoreflect`, `anypb`; emitted into `events` package and consumed by containerd event bus publishers/subscribers.
- **Risks/study notes:** Generated file (`DO NOT EDIT`); schema changes must happen in `.proto` and regen. `Any` runtime options are opaque at this layer (type-safety deferred to consumers).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/container.proto`
- **Purpose:** Canonical schema for container lifecycle metadata events.
- **Important symbols/config:** `ContainerCreate`, nested `Runtime`, `ContainerUpdate`, `ContainerDelete`; `option (containerd.types.fieldpath_all) = true`; `go_package=.../api/events;events`.
- **Dependencies/integration:** Imports `google/protobuf/any.proto` and `types/fieldpath.proto`; drives both protobuf and fieldpath codegen.
- **Risks/study notes:** Field numbers are wire contract; changing/removing fields requires compatibility discipline. `Runtime.options` is extensible but weakly typed without agreed type URLs.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/container_fieldpath.pb.go`
- **Purpose:** Generated fieldpath accessor helpers (`Field([]string) (string,bool)`) for filtering/querying event fields.
- **Important symbols/config:** `Field` methods for `ContainerCreate`, `ContainerCreate_Runtime`, `ContainerUpdate`, `ContainerDelete`; map-label lookup via `strings.Join(...)`; `Any` decode via `typeurl/v2.UnmarshalAny`.
- **Dependencies/integration:** Used by fieldpath-based selectors in event filtering pipelines.
- **Risks/study notes:** Non-string/complex coverage is limited; recursive `Field` assumptions on decoded `Any` are explicitly marked “probably not correct in many cases.”

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/content.pb.go`
- **Purpose:** Generated Go protobuf types for content store events.
- **Important symbols/config:** `ContentCreate{digest,size}`, `ContentDelete{digest}` plus descriptor/type-builder boilerplate.
- **Dependencies/integration:** `protoimpl`/`protoreflect`; participates in event stream payload typing.
- **Risks/study notes:** No semantic validation here (e.g., digest format/size bounds); consumers must validate.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/content.proto`
- **Purpose:** Source schema for content lifecycle events.
- **Important symbols/config:** `ContentCreate`, `ContentDelete`; `fieldpath_all=true`; `go_package` set to `events`.
- **Dependencies/integration:** Imports `types/fieldpath.proto` to enable generated fieldpath accessors.
- **Risks/study notes:** Keep field numbers stable; numeric field (`size`) exists in schema even if fieldpath output may not cover it.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/content_fieldpath.pb.go`
- **Purpose:** Fieldpath extraction for content events.
- **Important symbols/config:** `Field` for `digest`; explicit comment `// unhandled: size`.
- **Dependencies/integration:** Supports filter expressions that only rely on handled fields.
- **Risks/study notes:** Filters cannot directly match `size` via this helper; behavior gap vs full schema.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/doc.go`
- **Purpose:** Package-level doc stub for `events`.
- **Important symbols/config:** Declares package intent: protobuf types for containerd events.
- **Dependencies/integration:** Documentation-only file, no runtime behavior.
- **Risks/study notes:** Low risk; useful orientation anchor.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/image.pb.go`
- **Purpose:** Generated protobuf bindings for image events.
- **Important symbols/config:** `ImageCreate`, `ImageUpdate`, `ImageDelete` with `name` + `labels` maps.
- **Dependencies/integration:** Standard protobuf runtime integration into `events` Go package.
- **Risks/study notes:** Proto package namespace is `containerd.services.images.v1` while Go package remains `events`; this dual-namespace setup can confuse readers/tools if assumed equivalent.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/image.proto`
- **Purpose:** Source schema for image metadata events.
- **Important symbols/config:** Package `containerd.services.images.v1`; messages for create/update/delete; `fieldpath_all=true`.
- **Dependencies/integration:** Imports `types/fieldpath.proto`; generated code still lands in shared `events` Go package via `go_package`.
- **Risks/study notes:** Namespace mismatch (proto package vs Go package) is intentional but easy integration footgun for type-name expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/image_fieldpath.pb.go`
- **Purpose:** Fieldpath helpers for image events.
- **Important symbols/config:** Supports `name` and `labels`; map keys resolved via joined path segments.
- **Dependencies/integration:** Powers label-based event filtering.
- **Risks/study notes:** Dot-joined key strategy can be ambiguous if real label keys contain dots and callers expect hierarchical semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/namespace.pb.go`
- **Purpose:** Generated protobuf types for namespace lifecycle events.
- **Important symbols/config:** `NamespaceCreate`, `NamespaceUpdate`, `NamespaceDelete` with labels map on create/update.
- **Dependencies/integration:** Standard protobuf runtime scaffolding; consumed by event subscribers.
- **Risks/study notes:** No built-in constraints on namespace name/label content; validation external.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/namespace.proto`
- **Purpose:** Canonical schema for namespace events.
- **Important symbols/config:** Create/update/delete messages; `fieldpath_all=true`; `go_package` to `events`.
- **Dependencies/integration:** Imports `types/fieldpath.proto` to generate `Field` accessors.
- **Risks/study notes:** Treat as source of truth; regen required after edits.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/namespace_fieldpath.pb.go`
- **Purpose:** Generated fieldpath accessors for namespace messages.
- **Important symbols/config:** Handles `name` and `labels` for create/update; `name` for delete.
- **Dependencies/integration:** Enables namespace/label based event selection.
- **Risks/study notes:** Same map-key flattening caveat as other label maps.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/sandbox.pb.go`
- **Purpose:** Generated protobuf types for sandbox lifecycle events.
- **Important symbols/config:** `SandboxCreate`, `SandboxStart`, `SandboxExit` (`exit_status`, `exited_at:timestamppb.Timestamp`).
- **Dependencies/integration:** Depends on protobuf timestamp type; used for sandbox runtime event emission.
- **Risks/study notes:** Timestamp and status semantics are transport-only here; no normalization/validation.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/sandbox.proto`
- **Purpose:** Source schema for sandbox events.
- **Important symbols/config:** Three messages around create/start/exit; `go_package` set, but no explicit `fieldpath_all` option in file.
- **Dependencies/integration:** Imports `google/protobuf/timestamp.proto`.
- **Risks/study notes:** Lacks fieldpath option unlike many sibling protos, yet fieldpath code exists in tree; worth checking generator config consistency if behavior diverges.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/sandbox_fieldpath.pb.go`
- **Purpose:** Fieldpath extraction for sandbox messages.
- **Important symbols/config:** Handles `sandbox_id`; marks `exit_status` and `exited_at` as unhandled for `SandboxExit`.
- **Dependencies/integration:** Supports limited field-based filtering for sandbox events.
- **Risks/study notes:** Cannot filter by exit code/timestamp through this helper; only sandbox ID path is supported.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/snapshot.pb.go`
- **Purpose:** Generated protobuf types for snapshotter events.
- **Important symbols/config:** `SnapshotPrepare{key,parent,snapshotter}`, `SnapshotCommit{key,name,snapshotter}`, `SnapshotRemove{key,snapshotter}`.
- **Dependencies/integration:** Standard proto runtime; emitted by snapshot operations and consumed by observers.
- **Risks/study notes:** Field numbering skips to tag `5` for `snapshotter` (compat pattern); preserve tags as-is during evolution.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/snapshot.proto`
- **Purpose:** Source schema for snapshot lifecycle events.
- **Important symbols/config:** Prepare/commit/remove messages; `fieldpath_all=true`.
- **Dependencies/integration:** Imports `types/fieldpath.proto`; drives protobuf + fieldpath generation.
- **Risks/study notes:** Non-sequential field numbers imply prior compatibility history; avoid renumbering.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/snapshot_fieldpath.pb.go`
- **Purpose:** Fieldpath access for snapshot messages.
- **Important symbols/config:** Full string-field coverage for `key`, `parent`, `name`, `snapshotter`.
- **Dependencies/integration:** Useful for snapshotter-specific routing/filtering.
- **Risks/study notes:** Straightforward and more complete than some peers (no unhandled numeric/time fields).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/task.pb.go`
- **Purpose:** Generated protobuf bindings for task/process lifecycle events (largest event family here).
- **Important symbols/config:** `TaskCreate`, `TaskStart`, `TaskDelete`, `TaskIO`, `TaskExit`, `TaskOOM`, `TaskExecAdded`, `TaskExecStarted`, `TaskPaused`, `TaskResumed`, `TaskCheckpointed`; imports `types.Mount` and `timestamppb.Timestamp`.
- **Dependencies/integration:** Core integration point for runtime state transitions; heavily used by containerd clients watching process events.
- **Risks/study notes:** Rich schema but no in-message validation; `TaskDelete.id` comment defines subtle semantic default (`""` matches init exec). Changes here have broad downstream impact.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/task.proto`
- **Purpose:** Canonical schema for task and exec lifecycle signaling.
- **Important symbols/config:** 11 messages; includes IO shape and exit metadata; `fieldpath_all=true`.
- **Dependencies/integration:** Imports timestamp, fieldpath extension, and `types/mount.proto`.
- **Risks/study notes:** Backward compatibility is critical due ecosystem usage; keep tag numbers and semantic comments stable.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/events/task_fieldpath.pb.go`
- **Purpose:** Generated fieldpath methods for task messages.
- **Important symbols/config:** Handles many string fields and `TaskIO.terminal` via `fmt.Sprint`; explicitly unhandled in multiple messages: `pid`, `exit_status`, `exited_at`, `rootfs`.
- **Dependencies/integration:** Enables selective event filtering, but only for handled fields.
- **Risks/study notes:** Major filterability gap for numeric/time/rootfs data; recursive `io` handling follows same “assume target has Field” pattern seen elsewhere.

